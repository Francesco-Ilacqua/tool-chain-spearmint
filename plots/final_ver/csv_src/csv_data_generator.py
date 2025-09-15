import pandas as pd
import json
import os
from .excel_col_fix import adjust
from .csv_to_latex import generate_latex_table
from .main_src.helpers import humanizer

csv_path = ""
settings_path = ""
output_path=""
acc_name_global="default_acc"

df = pd.DataFrame({})
sub_dfs = {}
df_empty = pd.DataFrame({})
settings = {}

def save_json(dati, file_path):
    with open(file_path, 'w') as file:
        json.dump(dati, file, indent=4)
        
def load_json(file_path):
    if os.path.exists(file_path):
        with open(file_path, 'r') as file:
            data = json.load(file)
        return data
    else:
        return None
    
def export_df(data, file_name, path):
    
    xlsx_folder, csv_folder = f"{path}/xlsx", f"{path}/csv"
    latex_folder = f"{path}/latex"
    if not os.path.exists(xlsx_folder):
        os.makedirs(xlsx_folder)
    if not os.path.exists(csv_folder):
        os.makedirs(csv_folder)
    if not os.path.exists(latex_folder):
        os.makedirs(latex_folder)

    
    data.to_excel(f'{xlsx_folder}/{file_name}.xlsx', index=False)
    adjust(f'{xlsx_folder}/{file_name}.xlsx')

    data.to_csv(f'{csv_folder}/{file_name}', index=False, decimal=".")
    
    cap=humanizer(acc_name_global + " " + file_name)
    lab=humanizer(acc_name_global+ " " + file_name)
    generate_latex_table(data, f'{latex_folder}/{acc_name_global}_{file_name}.tex', caption=cap, label=lab, acc_name=acc_name_global )
    
    # BUG data is the dataframe, need to create latex folder + export the right file
    # TODO from here -> aggiungere la generazione delle tabelle in latex
        
def init_data(DataFrame=None):
    global df, settings

    df = pd.read_csv(csv_path, decimal=".") if DataFrame is None else DataFrame
    loaded_settings = load_json(settings_path)
    settings = loaded_settings if loaded_settings is not None else {}

    #for col in df.columns:
    #    print(col)
        
def configure_base(profile_name, auto=False):
    """ Define settings for the generation of sub-DF """
    global settings  
    
    print("Define sub_table content")
    sub_settings = settings.get(profile_name, {})
    config = sub_settings.get("config", {})
    
    for col_name in df.columns:
        config[col_name] = { "group": config.get(col_name, {}).get("group", ""),
                            "new_name": config.get(col_name, {}).get("new_name", ""),
                            "translation": config.get(col_name, {}).get("translation", "") }

    if auto:
        for col_name in df.columns:
            #print("\nColumn:", col_name)
            group = input("Insert group: ")
            new_name = input("Insert new name: ")
            translation = input("Insert translation: ")

            config[col_name] = { "group": group, "new_name": new_name, "translation": translation }
    else:
        col_name = input("chose a coulumn to edit (empty input to end): ")
        while col_name != "":
            group = input("Insert group: ")
            new_name = input("Insert new name: ")
            translation = input("Insert translation: ")
            config[col_name] = { "group": group, "new_name": new_name, "translation": translation }
            
            col_name = input("chose a coulumn to edit (empty input to end): ")
    
    sub_settings["config"] = config
    settings[profile_name] = sub_settings    
    save_json(settings, settings_path)
    
def configure_translation(profile_name):
    """ Here are saved translations for names, to improve HUMAN readability"""
    global settings 
    sub_settings = settings.get(profile_name, {})
    translations = sub_settings.get("translation", {})
    print(f"Current translations: \n {translations}")
    
    category = input("Select category, or press Enter to skip: ")
    while category != "":
        base_value = input("Insert base value: ")
        destination_value = input("Insert destination value: ")
        
        if category not in translations:
            translations[category] = {}

        if base_value and destination_value:
            translations[category][base_value] = destination_value
        else:
            print("Invalid input, skipping...")
        category = input("Select category, or press Enter to skip: ")
    sub_settings["translation"] = translations
    settings[profile_name] = sub_settings
    save_json(settings, settings_path)
    
def define_tables(profile_name):
    """ Here are defined tables"""
    global settings
    sub_settings = settings.get(profile_name, {})
    table_groups = sub_settings.get("table_groups", {})
    possible_groups = []
    for key, value in sub_settings["config"].items():
        g= value["group"]
        if g not in possible_groups:
            possible_groups.append(g)
    print(f"possible groups of column: {possible_groups}")
    print(f"table groups of sub-table: {table_groups}")
    while True:
        a = input("insert group to modify: ")
        if a == "":
            break
        if a not in table_groups.keys() and a !="":
            table_groups[a]={}
            print(f"added {a} group")
        while True:
            b=input(f'add/remove column group : current {table_groups[a].get("column_groups", "")}: \n')
            if table_groups[a].get("column_groups", "") == "":
                table_groups[a]["column_groups"]=[]
            if b == "":
                break
            if b not in table_groups[a]["column_groups"]:
                table_groups[a]["column_groups"].append(b)
            elif b in table_groups[a]["column_groups"]:
                table_groups[a]["column_groups"].remove(b)
        while True:
            b=input(f'add/remove single col : current {table_groups[a].get("column_single", "")}: \n')
            if table_groups[a].get("column_single", "") == "":
                table_groups[a]["column_single"] = []
            if b == "":
                break
            if b not in table_groups[a]["column_single"]:
                table_groups[a]["column_single"].append(b)
            elif b in table_groups[a]["column_single"]:
                table_groups[a]["column_single"].remove(b)
        while True:
            b=input(f'add/remove filter col : current {table_groups[a].get("column_filter", None)}: \n')
            if table_groups[a].get("column_filter", "") == "":
                table_groups[a]["column_single"] = None
            if b == "":
                break
            if b == table_groups[a].get("column_filter"):
                table_groups[a]["column_filter"]==""
            elif b != table_groups[a].get("column_filter"):
                if b in list(df.columns):
                    table_groups[a]["column_filter"]=b
                else:
                    print(f"missing col : {b}")
    sub_settings["table_groups"] = table_groups
    settings[profile_name] = sub_settings
    save_json(settings, settings_path)
    
def translate_columns_name(profile_name):
    """
    This function translates column names based on predefined translations 
    in the settings JSON file and updates the DataFrame columns accordingly.
    """
    global df, settings
    sub_settings = settings.get(profile_name, {})
    config = sub_settings.get("config", {})
    
    # Loop through the columns of the DataFrame
    for col in df.columns:
        new_name = config.get(col, {}).get("new_name", None)
        if new_name is None:
            print(f"Error: No new name for column {col}")
            exit()  # Termina l'esecuzione se manca il nuovo nome
        elif new_name == "":
            print(f"Warning: New name for column {col} is empty. Skipping.")
            continue  # Salta la colonna se il nuovo nome è vuoto
        elif isinstance(new_name, str):
            df.rename(columns={col: new_name}, inplace=True)
            
            # Gestione della traduzione, se applicabile
            translation_group = config.get(col, {}).get("translation", "")
            if translation_group != "":
                translation_dict = sub_settings.get(translation_group, None)
                if translation_dict is not None:
                    df[new_name] = df[new_name].replace(translation_dict)
                else:
                    print(f"Error: Bad translation dictionary for {col}")
    
    
def export_data(profile_name, generate_occurency=True, export=True):
    # Retrieve the table settings for the given profile
    table_groups = settings.get(profile_name, {}).get("table_groups", {})
    single_cols = table_groups.get("column_single", [])
    # Iterate over the groups in the profile's table settings
    for group_name, group_settings in table_groups.items():
        filter_ = table_groups[group_name].get("column_filter", "")
        # Create a copy of the empty DataFrame for each group
        sub_dfs[group_name] = df_empty.copy()
        wdf = sub_dfs[group_name]
        # Copy columns from df based on the column groups
        # for each column group to export
        for col_group in group_settings["column_groups"]:
            # for each col defined inside config
            for col, col_settings in settings[profile_name]["config"].items():
                # if that col is defined in that specified group
                if col_settings["group"] == col_group:
                    # if that col is defined inside the dataframe
                    if col in df.columns:
                        # copy with the new name
                        wdf[col_settings["new_name"]] = df[col].copy()
                        # if it has a specified translation
                        if col_settings["translation"] != "":
                            translation = col_settings["translation"]
                            in_use_translation=settings[profile_name]["translation"].get(translation, None)
                            if in_use_translation is not None:
                                translation =  {float(k): v for k, v in in_use_translation.items()}
                                wdf[col_settings["new_name"]] = wdf[col_settings["new_name"]].replace(translation)
        # Copy single columns from df
        for sc in single_cols:
            if sc in df.columns:
                new_name = settings[profile_name]["config"].get(sc, sc).get("translation", sc)
                wdf[new_name] = df[sc].copy()
                #here translate
        # Apply the filter if specified
        if filter_:
            if filter_ in df.columns:
                new_name = settings[profile_name]["config"].get(filter_, filter_).get("translation", filter_)
                wdf[new_name] = df[filter_].copy()
                wdf = wdf[wdf[new_name]]  # Filter out rows where filter column is NaN
                #print(wdf_filtered)
            else:
                print(f"Warning: Filter column '{filter_}' not found in DataFrame.")
        # Export the DataFrame if export is enabled
        if export:
            export_df(wdf, f"{group_name}.csv", output_path)
            col_to_sort = group_name.split("_")[1]
            if col_to_sort == "A" :
                col_to_sort="Latency"
            wdf_temp = wdf.sort_values(by=col_to_sort, ascending=True)
            export_df(wdf_temp, f"{group_name}_sorted_{col_to_sort}.csv", path=f"{output_path}/sorted")
            
        # Generate occurrence data if required
        if generate_occurency:
            wdf_occ = calculate_occurrences_for_all(wdf)
            export_df(wdf_occ, f"{group_name}_occurrences.csv", output_path)

def calculate_occurrences_for_all(df, exclude_columns=["iteration", "index"]):
    occurrences_list = []
    df_temp = df.copy()
    df_temp = df_temp.drop(columns=["Latency", "Power", "Area", ""])
    # Iterate over columns to calculate occurrences
    for column in df_temp.columns:
        if column not in exclude_columns:
            occurrences = df_temp[column].value_counts(normalize=True).reset_index()
            occurrences.columns = [f'{column}_Val', f'{column}_Occ']
            occurrences[f'{column}_Occ'] = (occurrences[f'{column}_Occ']*100).round(2)
            occurrences_list.append(occurrences)
    
    # Concatenate the occurrences DataFrames along columns
    if occurrences_list:
        result_df = pd.concat(occurrences_list, axis=1, join="outer")
        return result_df
    else:
        # If no columns were added, return an empty DataFrame
        return pd.DataFrame()
    

def main(config_mode=False, profile="fc", csv_path_="csv_analysis_output/df_output.csv", settings_path_ = "csv_data_generator_settings.json", output_path_="csv_data_generator_output" ):
    global csv_path, settings_path, output_path
    csv_path = csv_path_
    settings_path = settings_path_
    output_path=output_path_
    
    if not os.path.exists(output_path_):
        os.makedirs(output_path_)  

    init_data()
    if config_mode:
        # configures the output tables
        configure_base(profile)
        define_tables(profile)
        configure_translation(profile)
        translate_columns_name(profile)
        
    export_data(profile)
    
def fast_config(profile="fc", csv_path_="csv_analysis_output/df_output.csv", settings_path_ = "csv_data_generator_settings.json", output_path_="csv_data_generator_output"):
    global csv_path, settings_path, output_path
    csv_path = csv_path_
    settings_path = settings_path_
    output_path=output_path_
    
    if not os.path.exists(output_path_):
        os.makedirs(output_path_)  
        
    configure_base(profile)
    define_tables(profile)
    configure_translation(profile)
    translate_columns_name(profile)
    
def fast_run(dataframe=None, profile="fc", csv_path_="csv_analysis_output/df_output.csv", settings_path_ = "csv_data_generator_settings.json", output_path_="csv_data_generator_output", acc_name="default_acc"):
    global csv_path, settings_path, output_path, acc_name_global
    acc_name_global=acc_name
    csv_path = csv_path_
    settings_path = settings_path_
    output_path=output_path_
    
    if not os.path.exists(output_path_):
        os.makedirs(output_path_)  

    init_data(DataFrame=dataframe)
    export_data(profile)


if __name__ == "__main__":
    main()
