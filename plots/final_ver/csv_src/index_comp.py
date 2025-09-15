# py written for comparing indices 
import pandas as pd
import argparse
import os
from .csv_to_latex import generate_latex_table 

def create_acronym(text: str) -> str:
    text = text.replace("pareto", "")
    text = text.replace(".csv", "")
    text = text.replace("(", "")
    text = text.replace(")", "")
    text_modified = text.replace(" ", "_")
    words = text_modified.split("_")
    acronym = "".join(word[0].upper() for word in words if word)
    return acronym

def rename_cols(df):
    custom_translations = {
        'iteration': 'Iter.',
        'occurrences': 'Occ'  
        }
    df = df.rename(columns=lambda col: custom_translations.get(col, create_acronym(col)), inplace=True)



def load_csv_files(file_list, path=""):
    
    dataframes = {file: pd.read_csv(os.path.join(path, file)) for file in file_list}
    return dataframes

def create_summary_table(dataframes):
    iteration_sets = {file: set(df['iteration']) for file, df in dataframes.items()}
    all_iterations = sorted(set().union(*iteration_sets.values()))
    summary_data = {'iteration': all_iterations}
    
    for file, iterations in iteration_sets.items():
        summary_data[file] = [iteration in iterations for iteration in all_iterations]
    
    return pd.DataFrame(summary_data)

def sort_by_occurrences(summary_table):
    summary_table['occurrences'] = summary_table.iloc[:, 1:].sum(axis=1)
    return summary_table.sort_values(by='occurrences', ascending=False)

def generate_example_files():
    example_data = [
        {"iteration": [1, 2, 3, 4], "latency": [10, 20, 30, 40], "power": [5, 6, 7, 8]},
        {"iteration": [2, 3, 5, 6], "latency": [15, 25, 35, 45], "power": [5.5, 6.5, 7.5, 8.5]},
        {"iteration": [1, 3, 4, 7], "latency": [12, 22, 32, 42], "power": [5.2, 6.2, 7.2, 8.2]},
        {"iteration": [3, 4, 6, 8], "latency": [14, 24, 34, 44], "power": [5.8, 6.8, 7.8, 8.8]}
    ]
    
    filenames = ["file1.csv", "file2.csv", "file3.csv", "file4.csv"]
    
    for filename, data in zip(filenames, example_data):
        df = pd.DataFrame(data)
        df.to_csv(filename, index=False)
    
    print("Example CSV files generated.")
    
def rename_TF(filepath, times_en=False):
    with open(filepath, 'r') as file:
        tex_content = file.read()

    tex_content = tex_content.replace('True', r'$\checkmark$')
    if times_en:
        tex_content = tex_content.replace('False', r'$\times$')
    else:  
        tex_content = tex_content.replace('False', r' ')


    with open(filepath, 'w') as file:
        file.write(tex_content)
    
def main():
    parser = argparse.ArgumentParser(description='Process multiple CSV files to generate a summary table.')
    parser.add_argument('files', metavar='F', type=str, nargs='*', help='List of CSV files to process')
    parser.add_argument('--sort', action='store_true', help='Sort iterations by number of occurrences')
    parser.add_argument('--generate-examples', action='store_true', help='Generate example CSV files')
    
    args = parser.parse_args()
    
    if args.generate_examples:
        generate_example_files()
        return
    
    if not args.files:
        print("No files provided. Use --generate-examples to create example files.")
        return
    
    dataframes = load_csv_files(args.files)
    summary_table = create_summary_table(dataframes)
    
    if args.sort:
        summary_table = sort_by_occurrences(summary_table)
    
    print(summary_table)
    summary_table.to_csv("summary.csv", index=False)

def index_summary(acc_name, path_main ):
    
    path= os.path.join(path_main, "csv/")
    files = ["pareto_A_P_L.csv", "pareto_Latency_Area.csv", "pareto_Latency_Power.csv", "pareto_Power_Area.csv"]
    
    dataframes = load_csv_files(file_list=files, path=path)
    summary_table = create_summary_table(dataframes)
    
    #summary_table.to_csv(os.path.join(path, "summary.csv"), index=False)
    summary_table = sort_by_occurrences(summary_table)
    summary_table.to_csv(os.path.join(path, "summary_sorted.csv"), index=False)
    rename_cols(summary_table)
    cap="Summary table for pareto indexes"
    lab="Summary table for pareto indexes"
    filename=os.path.join(path_main, f"./latex/{acc_name}_summary.tex")
    generate_latex_table(df_good=summary_table, filename=filename, caption=cap, label=lab, acc_name=acc_name)
    rename_TF(filename)

if __name__ == "__main__":

    print(create_acronym("pareto_Power_Area.csv"))
    exit()
    #index_summary("")
    #main()
    pass