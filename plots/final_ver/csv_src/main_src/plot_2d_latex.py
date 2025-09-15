import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import os
import csv_src.custom_plot_settings as csp 


def plot_external_conditional(df, col_x, col_y, col_flag=None, col_color=None, zoom="all", show=True, save_path=None, loglog=False, latency_col="", pareto_col="", interpol=True, ax=None):
    units = {latency_col: "ns", "Power": "mW", "Area": "um^2"}

    # Add grid to the plot
    ax.grid(True, which="both", linewidth=0.5, zorder=0)
    
    col1, col2 = df[col_x], df[col_y]
    flag, pareto_flag = df[col_flag], df[pareto_col]
    
    # Create scatter plot
    scatter = ax.scatter(col1, col2, c=df[col_color] if col_color else 'blue', cmap="rainbow" if col_color else None, marker='o', label=f'Points ({len(col1)})', zorder=3)
    
    # Highlight points based on flags
    ax.scatter(col1[flag == 1], col2[flag == 1], marker='x', color='black', label=f'{col_flag} ({sum(flag)})', zorder=3)
    ax.scatter(col1[pareto_flag == 1], col2[pareto_flag == 1], s=80, facecolors='none', edgecolors='k', label=f'Pareto ({sum(pareto_flag)})', zorder=3)
    
    # Add interpolation if requested
    if interpol:
        sorted_points = sorted(zip(col1[flag == 1], col2[flag == 1]))
        ax.plot(*zip(*sorted_points), linewidth=0.8, color='black', label=f'Interpolated {col_flag}', zorder=3)
        x_interp, y_interp = zip(*sorted_points)  # Estrai le coordinate della linea


    
    # Set zoom settings
    if zoom:
        x_min, x_max = col1.min(), col1.max()
        y_min, y_max = col2.min(), col2.max()
        if zoom == "pareto":
            #x_min, x_max, y_min, y_max = col1[flag == 1].min(), col1[flag == 1].max(), col2[flag == 1].min(), col2[flag == 1].max()
            # print(col1[flag == 1], col2[flag == 1])
            x_min, x_max = min(x_interp), max(x_interp)
            y_min, y_max = min(y_interp), max(y_interp)
        elif zoom == "pareto_APL":
            x_min, x_max, y_min, y_max = col1[pareto_flag == 1].min(), col1[pareto_flag == 1].max(), col2[pareto_flag == 1].min(), col2[pareto_flag == 1].max()
        
        # Different zoom levels
        if zoom == "pareto_APL":
            ax.set_xlim(x_min * 0.7, x_max * 1.3)
            ax.set_ylim(y_min * 0.7, y_max * 1.3)
        elif zoom == "pareto":
            ax.set_xlim(x_min * 0.85, x_max * 1.15)
            ax.set_ylim(y_min * 0.85, y_max * 1.15)
        elif zoom != "all":  # Per "all" non cambiamo i limiti
            ax.set_xlim(x_min * 0.85, x_max * 1.15)
            ax.set_ylim(y_min * 0.85, y_max * 1.15)
    
    # print(f"{x_min}, {x_max}, {y_min}, {y_max}")    
    # Axis labels and log scale settings
    ax.set_xlabel(f"{col_x} [{units.get(col_x, '')}] log:{loglog}")
    ax.set_ylabel(f"{col_y} [{units.get(col_y, '')}] log:{loglog}")
    
    if loglog:
        ax.set_xscale("log")
        ax.set_yscale("log")
    
    # Add legend
    ax.legend(loc='upper right')

    return scatter  # Return scatter object for colorbar reference


def plot_subplots(df, plot_configs, show=True, save_path=None, log=True, output_folder_plot=None):
    # Create subplots (side-by-side graphs)
    fig, axs = plt.subplots(1, len(plot_configs), figsize=(16, 9))
    fig.subplots_adjust(
        top=0.95,    
        bottom=0.17, 
        left=0.06,   
        right=0.95,  
        hspace=0.25,  
        wspace=0.25  
    )
    csp.apply_style()

    scatter_data = None  # Placeholder for scatter data

    if len(plot_configs) == 1:
        axs = [axs]  # Ensure axs is always an array

    # Iterate through plot configurations and assign axes
    for i, config in enumerate(plot_configs):
        ax = axs[i]

        scatter_data = plot_external_conditional(
            df,
            col_x=config["col_x"],
            col_y=config["col_y"],
            col_flag=config["col_flag"],
            col_color="iteration",
            zoom=config["flag_zoom"],
            show=False,
            save_path=output_folder_plot,
            loglog=config["log"],
            latency_col="Latency",
            pareto_col="pareto_A_P_L",
            ax=ax
        )
    
    # Add shared colorbar for all subplots
    if scatter_data:
        cbar_ax = fig.add_axes([0.05, 0.05, 0.9, 0.03])  # Position colorbar below figure
        cbar = plt.colorbar(scatter_data, cax=cbar_ax, orientation="horizontal")
        cbar.set_label("Iteration")
    
    # Adjust layout to prevent overlap between colorbar and axes
    # plt.tight_layout(pad=3.0)
    
    # Show the plot
    if show:
        plt.show()
        

    # Save the figure if requested
    if save_path and not show:
        os.makedirs(os.path.dirname(save_path), exist_ok=True)
        plt.savefig(f"{save_path}.png", bbox_inches='tight', dpi=300)




def test_plot_external_conditional_from_csv(df, show_plot=False):

    # flag_zoom = "pareto"  # Opzioni: "all", "pareto_APL", "pareto"
    
    plot_configs_LAl = [
        {"col_x": "Area", "col_y": "Latency", "col_flag": "pareto_Latency_Area", "col_name_3": "Power", "flag_zoom" : "all", "log" : True},
        {"col_x": "Area", "col_y": "Latency", "col_flag": "pareto_Latency_Area", "col_name_3": "Power", "flag_zoom" : "pareto", "log" : True},
        {"col_x": "Area", "col_y": "Latency", "col_flag": "pareto_Latency_Area", "col_name_3": "Power", "flag_zoom" : "pareto_APL", "log" : True},
    ]      
    
    plot_configs_LA = [
        {"col_x": "Area", "col_y": "Latency", "col_flag": "pareto_Latency_Area", "col_name_3": "Power", "flag_zoom" : "all", "log" : True},
        {"col_x": "Area", "col_y": "Latency", "col_flag": "pareto_Latency_Area", "col_name_3": "Power", "flag_zoom" : "pareto", "log" : True},
        #{"col_x": "Area", "col_y": "Latency", "col_flag": "pareto_Latency_Area", "col_name_3": "Power", "flag_zoom" : "pareto_APL", "log" : True},
    ]      
    
    plot_configs_LP = [
        {"col_x": "Power", "col_y": "Latency", "col_flag": "pareto_Latency_Power", "col_name_3": "Area", "flag_zoom" : "all", "log" : True},
        {"col_x": "Power", "col_y": "Latency", "col_flag": "pareto_Latency_Power", "col_name_3": "Area", "flag_zoom" : "pareto", "log" : True},
        
    ]
    
    plot_configs_AP = [
        {"col_x": "Power", "col_y": "Area", "col_flag": "pareto_Power_Area", "col_name_3": "Latency", "flag_zoom" : "all", "log" : True},
        {"col_x": "Power", "col_y": "Area", "col_flag": "pareto_Power_Area", "col_name_3": "Latency", "flag_zoom" : "pareto", "log" : True},
        
    ]
    
    plot_subplots(df, plot_configs_LA, show=show_plot, save_path="plots/ltx/pareto_LA")
    plot_subplots(df, plot_configs_LP, show=show_plot, save_path="plots/ltx/pareto_LP")
    plot_subplots(df, plot_configs_AP, show=show_plot, save_path="plots/ltx/pareto_AP")
    
def slave(df):
    test_plot_external_conditional_from_csv(df)

def main():
    
    fc = "/home/fx/Scrivania/tc_csv_data/final_ver/_final_fc/data/fc_out.csv"
    conv = "/home/fx/Scrivania/tc_csv_data/final_ver/_final_conv/data/conv_out.csv"
    
    csv_path = conv
    if not os.path.exists(csv_path):
        print(f"Errore: Il file {csv_path} non esiste.")
        return
    df = pd.read_csv(csv_path)

    test_plot_external_conditional_from_csv(df, show_plot=True)

if __name__ == "__main__":
    main()
