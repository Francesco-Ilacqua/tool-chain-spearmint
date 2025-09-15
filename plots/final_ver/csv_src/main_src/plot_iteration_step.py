import matplotlib.pyplot as plt
from .helpers import humanizer
import matplotlib.ticker as mticker  
# import matplotlib
# matplotlib.use('TkAgg')

def plot_pareto_number( df, max_iteration, pareto_sets_c_names, save_path, show=False):
    
    plt.figure(figsize=(10, 6))
    colors=["red", "blue", "green", "orange" ]
    for index, ps in enumerate(pareto_sets_c_names):
        max_value = df[ps].max()
        df[f'{ps}_norm'] = (df[ps] / max_value) * 100
        
        plt.plot(df['iteration'], df[f'{ps}_norm'], label=humanizer(ps+f"({int(max_value)})"), linestyle='-', color=colors[index])

    plt.xlabel('Iteration')
    plt.ylabel("Percentage of pareto points found")
    plt.title(f'Pareto points for {max_iteration} iterations')
    plt.legend()

    #plt.grid(True)
    plt.grid(which='both', linestyle='--', linewidth=0.5)
    plt.gca().yaxis.set_major_formatter(mticker.PercentFormatter())

    
    if show:
        plt.show()
    
    if save_path:
        plt.savefig(f"{save_path}/pareto_found.png", bbox_inches='tight', dpi=400)
        print(f'Graph saved in {save_path}/pareto_found.png')