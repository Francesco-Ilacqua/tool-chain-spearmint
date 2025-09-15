import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os
#from .main_src.helpers import humanizer

scatter_list = []
plot_list = []

def normalizer(x_list, log=False):
    
    x_min = min(x_list)
    if log:
        x_list = [np.log(x / x_min) for x in x_list]
    else:
        x_list = [x / x_min for x in x_list]
    return x_list


# def distance(x, y):
#     return np.sqrt(np.array(x)**2 + np.array(y)**2)

def dist_2d( x1, y1, x2, y2):
    return np.sqrt( (x1-x2)**2 + (y1-y2)**2 )

def eval_min_d(group, log=False):
    
    min_d = []
    already_discovered = []
    
    for i in range(len((group["x"]))):
        
        min_dist = 0
        x1, y1 = group["x"][i], group["y"][i]
        if i != 0 :
            min_dist = np.inf
            for p in already_discovered:
                x2, y2 = p[0], p[1]
                dist = dist_2d(x1, y1, x2, y2)
                if min_dist > dist:
                    dist = np.log(dist) if log else dist
                    min_dist = dist
                    
        already_discovered.append((x1, y1))
        if min_dist != -np.inf:
            min_d.append(min_dist)
        else:
            min_d.append(-4)
    return min_d

def plot_traces(data, show=False, output_path=".", log=False):
    plt.figure(figsize=(12, 8))
    
    cps.apply_style()

    for label, group in data.items():
        dist = group["mind"]
        it = group["it"]  # utile per annotazioni o gradienti, se vuoi

        dist = np.array(dist)               # Assicurati che sia un ndarray
        dist = np.where(dist > 10, np.log10(dist)+10, dist)

        # Puoi usare scatter o plot a seconda dell'effetto che vuoi
        plt.plot(it, dist, label=label, marker='o')  # o plt.scatter(x, y)

    plt.ylabel("minimum distance")
    plt.xlabel("iterations")
    
    # plt.yscale('log')
    
    plt.title("Pareto points minimum distance over iterations")
    plt.legend()
    plt.grid(True)

    os.makedirs( "plots/max_min_d_new/", exist_ok=True)
    plt.savefig(f"plots/max_min_d_new/united_{log}.png", bbox_inches='tight', dpi=300)
    print(f"Trace saved in : plots/max_min_d_new/united_{log}.png")

    if show:
        plt.show()
    else:
        plt.close()



def main(df, col_groups="all", show=False, acc_name="default"):
    
    # temp hot fix
    # df.to_csv(f'temp_{acc_name}.csv', index=False)
    
    df = df.sort_values(by='iteration')

    if col_groups=="all":
        col_groups = []
        col_groups += [ ("Area", "Power", "pareto_Power_Area"), ]
        col_groups += [ ("Latency", "Power", "pareto_Latency_Power"), ]
        col_groups += [ ("Latency", "Area", "pareto_Latency_Area"), ]
        
        
    data = {}
    for col_group in col_groups:
        log1 = False
        
        filtered_df = df[df[col_group[2]]][[col_group[0], col_group[1], "iteration"]]
        #filtered_df = df
        
        data[col_group[2]] = {  "x": normalizer(filtered_df[col_group[0]].tolist(), log1), 
                                "y": normalizer(filtered_df[col_group[1]].tolist(), log1),
                                "it": filtered_df["iteration"].tolist() }
        
        data[col_group[2]]["mind"] = eval_min_d(data[col_group[2]], False)
        
    
    plot_traces(data, show=show, log=False)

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

# Run the main function if this script is executed
if __name__ == "__main__":
    import custom_plot_settings as cps
    
    test("temp_fc.csv")
    test("temp_conv.csv")
    # test()
    
else:
    import csv_src.custom_plot_settings as cps
    
