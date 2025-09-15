import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import os

def plot_external_conditional(df, col_x, col_y, col_flag=None, col_color=None, zoom="all", show=True, save_path=None, loglog=False, latency_col="", pareto_col="", interpol=True):
    units = {latency_col: "ns", "Power": "mW", "Area": "um^2"}
    
    plt.figure(figsize=(8, 6))
    plt.grid(True, which="both", linewidth=0.5, zorder=0)
    
    col1, col2 = df[col_x], df[col_y]
    flag, pareto_flag = df[col_flag], df[pareto_col]
    
    plt.scatter(col1, col2, c=df[col_color] if col_color else 'blue', cmap="rainbow" if col_color else None, marker='o', facecolors='none', label=f'Points ({len(col1)})', zorder=3)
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

def test_plot_external_conditional():
    np.random.seed(42)
    df = pd.DataFrame({
        "Latency": np.random.uniform(1e2, 1e5, 100),
        "Power": np.random.uniform(10, 1000, 100),
        "Area": np.random.uniform(1e3, 1e6, 100),
        "Pareto_Flag": np.random.choice([0, 1], 100, p=[0.8, 0.2]),
        "ALP_Flag": np.random.choice([0, 1], 100, p=[0.9, 0.1]),
        "Color": np.random.rand(100)
    })
    
    plot_external_conditional(df, "Latency", "Power", "Pareto_Flag", "Color", "all", True, None, False, "Latency", "ALP_Flag", True)

test_plot_external_conditional()
