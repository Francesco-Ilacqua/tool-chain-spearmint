import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import os

def plot_external_conditional(df, col_x, col_y, col_flag=None, col_color=None, zoom="all", show=True, save_path=None, loglog=False, latency_col="", pareto_col="", interpol=True, sub_plt=0, sub_plt_max=2):
    units = {latency_col: "ns", "Power": "mW", "Area": "um^2"}
    
    if sub_plt == 0:
        plt.figure(figsize=(8, 6))
    else:
        plt.subplot(1, sub_plt_max, sub_plt)
        
    plt.grid(True, which="both", linewidth=0.5, zorder=0)
    
    col1, col2 = df[col_x], df[col_y]
    flag, pareto_flag = df[col_flag], df[pareto_col]
    
    scatter = plt.scatter(col1, col2, c=df[col_color] if col_color else 'blue', cmap="rainbow" if col_color else None, marker='o', facecolors='none', label=f'Points ({len(col1)})', zorder=3)
    
    # Aggiungi la barra del gradiente
    if col_color:
        plt.colorbar(scatter, label=col_color)  # Aggiungi la colorbar con il label
    
    plt.scatter(col1[flag == 1], col2[flag == 1], marker='x', color='black', label=f'{col_flag} ({sum(flag)})', zorder=3)
    plt.scatter(col1[pareto_flag == 1], col2[pareto_flag == 1], s=80, facecolors='none', edgecolors='k', label=f'Pareto ({sum(pareto_flag)})', zorder=3)
    
    if interpol:
        sorted_points = sorted(zip(col1[flag == 1], col2[flag == 1]))
        plt.plot(*zip(*sorted_points), linewidth=0.8, color='black', label=f'Interpolated {col_flag}', zorder=3)
    
    if zoom:
        x_min, x_max = col1.min(), col1.max()
        y_min, y_max = col2.min(), col2.max()
        if zoom == "pareto":
            x_min, x_max, y_min, y_max = col1[flag == 1].min(), col1[flag == 1].max(), col2[flag == 1].min(), col2[flag == 1].max()
        elif zoom == "pareto_APL":
            x_min, x_max, y_min, y_max = col1[pareto_flag == 1].min(), col1[pareto_flag == 1].max(), col2[pareto_flag == 1].min(), col2[pareto_flag == 1].max()
        plt.xlim(x_min * 0.85, x_max * 1.15)
        plt.ylim(y_min * 0.85, y_max * 1.15)
    
    plt.xlabel(f"{col_x} [{units.get(col_x, '')}] log:{loglog}")
    plt.ylabel(f"{col_y} [{units.get(col_y, '')}] log:{loglog}")
    if loglog:
        plt.xscale("log")
        plt.yscale("log")
    
    plt.legend(loc='upper right')
    
    if save_path:
        os.makedirs(save_path, exist_ok=True)
        plt.savefig(f"{save_path}/{col_x}_vs_{col_y}_zoom_{zoom}_log_{loglog}.png", bbox_inches='tight', dpi=300)
    
    if show:
        plt.show()
        
        



def test_plot_external_conditional_from_csv(csv_path):
    if not os.path.exists(csv_path):
        print(f"Errore: Il file {csv_path} non esiste.")
        return
    
    df = pd.read_csv(csv_path)

    flag_zoom = "pareto"  # Opzioni: "all", "pareto_APL", "pareto"
    show_plot = False
    output_folder_plot = None
    
    log = True
    
    plot_configs = [
        {"col_x": "Power", "col_y": "Latency", "col_flag": "pareto_Latency_Power", "col_name_3": "Area", "sub_plt": 1},
        {"col_x": "Area", "col_y": "Latency", "col_flag": "pareto_Latency_Area", "col_name_3": "Power","sub_plt": 2},
    ]
    
    for config in plot_configs:
        plot_external_conditional(
            df,
            col_x=config["col_x"],
            col_y=config["col_y"],
            col_flag=config["col_flag"],
            col_color="iteration",
            zoom=flag_zoom,
            show=show_plot,
            save_path=output_folder_plot,
            loglog=log,
            latency_col= "Latency",
            pareto_col="pareto_A_P_L",
            sub_plt=config["sub_plt"],
            sub_plt_max=2
        )
    plt.show
        
def main():
    # Percorsi dei file CSV
    fc = "/home/fx/Scrivania/tc_csv_data/final_ver/_final_fc/data/fc_out.csv"
    conv = "/home/fx/Scrivania/tc_csv_data/final_ver/_final_conv/data/conv_out.csv"

    test_plot_external_conditional_from_csv(fc)

if __name__ == "__main__":
    main()
