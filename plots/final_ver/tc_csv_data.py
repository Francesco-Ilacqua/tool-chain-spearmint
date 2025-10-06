from csv_src.main import init, generate_pareto_cols, save_df_data, clean_folders, trim_and_sort
from csv_src.main import plot_2d_pareto, plot_3d_pareto, give_df, plot_pareto_advancement, save_acc_run
from csv_src.main import main_remove_duplicates, copy_tex_files
import csv_src.ev_max_min_distance as t4
import csv_src.csv_data_generator as cdg
import csv_src.index_comp as best_index
import csv_src.main_src.plot_2d_latex as plot_tex
import time
start_time = time.time()

sett_path= "config/csv_data_generator_settings.json"

def generic_acc_run(acc_name):
    my_csv=f"{acc_name}_starting_good.csv"
    # main df operations
    def run(acc_name=acc_name,  starting_csv= my_csv, possible_combos=8*8*4*3*3*4*4, update_csv=False):
        clean_folders()
        df_original = init(acc_name_=acc_name, csv_file_name_=starting_csv, possible_combos_=possible_combos, update_csv=update_csv)
        removed_rows_error = trim_and_sort()
        main_remove_duplicates(debug=False, output_print=True)
        generate_pareto_cols()
        plot_pareto_advancement(show=False)
        plot_2d_pareto(show_plot=False)
        plot_tex.slave(df=give_df())
        plot_3d_pareto(show=False, with_video=True)
        save_df_data(file_name=f"data/{acc_name}_out.csv")

    # performs main run
    run()
    df=give_df()
    # prints max min distances
    t4.main(df, acc_name=acc_name)
    # extracting subdfs
    cdg.fast_run(dataframe=df, csv_path_=f"data/{acc_name}_out.json" , profile=acc_name, settings_path_=sett_path, output_path_="data/sub_dfs/", acc_name=acc_name)
    # generates best index tables
    best_index.index_summary(acc_name, path_main="./data/sub_dfs/")
    
    # organizes output folders
    save_acc_run(acc_name=acc_name, my_csv=my_csv)
    # exports tex files
    copy_tex_files(f"_final_{acc_name}", "tex")
    

# generic_acc_run("fc")
generic_acc_run("conv")
print(f"--- {time.time() - start_time:.2f} seconds ---")
