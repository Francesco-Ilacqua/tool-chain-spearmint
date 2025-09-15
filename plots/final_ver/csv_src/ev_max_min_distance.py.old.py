import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os
#from .main_src.helpers import humanizer

scatter_list = []
plot_list = []

def analyze_max_min_distances(df, x_col='x', y_col='y', flag_col='flag', output_path=".", show=False):
    """
    Analyzes and plots the maximum of minimum distances between each flagged point
    and the previous flagged points.

    Parameters:
    df (pd.DataFrame): Input DataFrame containing at least `x_col`, `y_col`, and `flag_col` columns.
    x_col (str): Column name for the x-coordinate.
    y_col (str): Column name for the y-coordinate.
    flag_col (str): Column name for the flag indicating points of interest.

    Returns:
    None
    """
    global scatter_list
    global plot_list
    max_min_distances = []  
    flagged_coords = []
    
    x_max = np.max(pd.to_numeric(df[x_col]))
    y_max = np.max(pd.to_numeric(df[y_col]))
    df[x_col]= df[x_col]/x_max
    df[y_col]= df[y_col]/y_max

    xx = []
    xx_min = np.min(df["iteration"])
    xx_max = np.max(df["iteration"])

    for i in range(len(df)):
        i_exists = "iteration" in df.columns and not pd.isna(df["iteration"].iloc[i])
        if df[flag_col].iloc[i] and i_exists: 
            coords = np.array([df[x_col].iloc[i], df[y_col].iloc[i]])
            if len(flagged_coords) > 0:
                distances= []
                for older_coord in flagged_coords:
                    dx = coords[0] - older_coord[0]
                    dy = coords[1] - older_coord[1]
                    distance = np.sqrt(dx**2 + dy**2)
                    if distance > 0:
                        distances.append(distance)
                if len(distances) > 1 :
                    min_distance = np.min(distances)
                    max_min_distances.append(min_distance)
                    xx.append(df["iteration"].iloc[i])
            flagged_coords.append(coords)

    plt.figure(figsize=(16 , 9))
    label=f"pareto {x_col} {y_col}"
    
    # print(xx, max_min_distances)
    if max_min_distances == []:
        print("error empty vector")
        return []
    #print(max_min_distances)
    min_value = min(max_min_distances)
    # Normalizza i dati rispetto al minimo
    max_min_distances = [(x - min_value) / min_value for x in max_min_distances]
    
    current_scatter = plt.scatter(xx, max_min_distances, label=label)
    current_plot = plt.plot(xx, max_min_distances, label=f'line {label}', color='green', linestyle='-', marker='x')
    
    scatter_list = scatter_list + [ current_scatter ]
    plot_list = plot_list + [ current_plot ]

    plt.grid(True, which='major', linestyle='-', color='gray', linewidth=1.0)  # Major grid lines (thicker)
    plt.grid(True, which='minor', linestyle=':', color='gray', linewidth=0.5)  # Minor grid lines (thinner)

    plt.xlim(xx_min, xx_max)
    plt.xlabel('Iteration')
    plt.ylabel('Distance')
    plt.title("maximum of minimum distance between pareto points @ specific iteration")
    plt.legend(loc='upper right')
    plt.yscale('log')
    
    if not os.path.exists(output_path): 
        os.makedirs(output_path)
    file_path=f"{output_path}/{x_col}_vs_{y_col}_{flag_col}.png"
    plt.savefig(file_path, bbox_inches='tight', dpi=300)
    print(f'Graph saved in : {file_path}')
    
    if show:
        plt.show()
    
    return max_min_distances

def scatter_united(show=False, output_path="."):
    plt.clf()
    labels = []
    for scatter_obj in scatter_list:
        plt.scatter(scatter_obj.get_offsets()[:,0], scatter_obj.get_offsets()[:,1], label=scatter_obj.get_label())
        labels.append(scatter_obj.get_label())
    for index, line_plot in enumerate(plot_list):
        x, y = line_plot[0].get_xdata(), line_plot[0].get_ydata()
        plt.plot(x, y, linestyle='-', marker='x', label=f"line {labels[index]}")

    plt.grid(True, which='major', linestyle='-', color='gray', linewidth=1.0)  # Major grid lines (thicker)
    plt.grid(True, which='minor', linestyle=':', color='gray', linewidth=0.5)  # Minor grid lines (thinner)

    plt.xlabel('Iteration')
    plt.ylabel('Distance')
    plt.title("maximum of minimun discance between pareto points @ specific iteration")
    plt.legend(loc='upper right')
    plt.yscale('log')  # Use log scale if necessary
    if not os.path.exists(output_path): 
        os.makedirs(output_path)
    
    plt.savefig(f"{output_path}/united.png", bbox_inches='tight', dpi=300)
    print(f'Graph saved in : {output_path}/united.png')
    
    if show:
        plt.show()


def main(df, col_groups="all", show=False, acc_name="default"):
    
    # temp hot fix
    df.to_csv(f'temp_{acc_name}.csv', index=False)
    
    df = df.sort_values(by='iteration')

    if col_groups=="all":
        col_groups = []
        col_groups += [ ("Area", "Power", "pareto_Power_Area"), ]
        col_groups += [ ("Latency", "Power", "pareto_Latency_Power"), ]
        col_groups += [ ("Latency", "Area", "pareto_Latency_Area"), ]
    
    for col_group in col_groups:
        # print(f"evaluating maximum of minimun distances @ -th interation for : {col_group[0]} vs {col_group[1]} with {col_group[2]}")
        analyze_max_min_distances(df, x_col=col_group[0], y_col=col_group[1], flag_col=col_group[2], output_path="plots/max_min_d", show=show)
        
    scatter_united(show=show, output_path="plots/max_min_d")


def test(acc_temp_file=""):
    
    if acc_temp_file != "":
        df = pd.read_csv(acc_temp_file)
        main(df, show=True)
    else:
        # Set parameters for testing
        np.random.seed(0)
        num_points = 1100

        # Generate sample data
        data = {
            'x': np.random.rand(num_points) * 100,
            'y': np.random.rand(num_points) * 100,
            'flag': np.random.choice([True, False], size=num_points, p=[0.1, 0.9]),
            'iteration': np.arange(num_points)  # <--- questa riga risolve l'errore
        }
        df = pd.DataFrame(data)
        
        # Perform analysis
        distances = analyze_max_min_distances(df, show=True)  # noqa: F841

# Run the main function if this script is executed
if __name__ == "__main__":
    
    
    #test("temp_fc.csv")
    test("temp_conv.csv")
    # test()
