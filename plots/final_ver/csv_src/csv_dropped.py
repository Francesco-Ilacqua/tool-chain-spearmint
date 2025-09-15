import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import os
import csv_src.custom_plot_settings as csp

def detect_duplicates(df, subset, show=False):
    if not subset:
        print("Subset is empty. No columns specified for duplicate detection.")
        return None
    
    df_local = df.copy()
    
    # Standardize string formatting (strip, lowercase) and handle NaN values
    #df_local[subset] = df_local[subset].applymap(lambda x: str(x).strip().lower() if isinstance(x, str) else ("" if pd.isna(x) else x))
    #df_local[subset] = df_local[subset].map(lambda x: str(x).strip().lower() if isinstance(x, str) else ("" if pd.isna(x) else x))
    # hot fix by gpt
    for col in subset:
        df_local[col] = df_local[col].apply(lambda x: str(x).strip().lower() if isinstance(x, str) else ("" if pd.isna(x) else x))

    #df_local.fillna("", inplace=True)  # Handle NaN values by replacing them with empty strings
    df_local[subset] = df_local[subset].fillna("")
    
    # Find the first occurrence of each duplicate
    df_local['iteration_duplicate'] = df_local.groupby(subset)['iteration'].transform('min')
    
    # Count how many times each duplicate has been seen up to that point
    df_local['occurr_count'] = df_local.groupby(subset).cumcount() + 1

    # Compute cumulative duplicate count correctly
    df_local['global_duplicates_count'] = df_local.duplicated(subset=subset, keep=False).astype(int)
    df_local['global_duplicates_count'] = df_local.groupby(subset)['global_duplicates_count'].cumsum()
    
    # Check for iteration mismatch and create the corresponding column
    def check_iteration_mismatch(row):
        return 1 if row['iteration'] != row['iteration_duplicate'] else 0

    df_local['iteration_mismatch'] = df_local.apply(check_iteration_mismatch, axis=1)
    df_local['sum_iteration_mismatch'] = df_local['iteration_mismatch'].cumsum()
    
    max_sum = df_local['sum_iteration_mismatch'].max()
    df_local['norm_sum_iteration_mismatch'] = (df_local['sum_iteration_mismatch'] / max_sum) * 100  # Normalizzazione in percentuale

    plt.figure(figsize=(10, 6))
    csp.apply_style()
    
    
    # Identify changes in normalized duplicates for scatter points
    change_indices = [0] + [
        i for i in range(1, len(df_local['norm_sum_iteration_mismatch']))
        if df_local['norm_sum_iteration_mismatch'].iloc[i] != df_local['norm_sum_iteration_mismatch'].iloc[i-1]
    ]
    
    plt.plot(df_local['iteration'], df_local['norm_sum_iteration_mismatch'], linestyle='-', color='b', label=f"Normalized Duplicates {len(change_indices)}", linewidth=3)
    
    if change_indices and len(change_indices)<100:
        plt.scatter( df_local.iloc[change_indices]['iteration'], df_local.iloc[change_indices]['norm_sum_iteration_mismatch'],
                        color='r', marker='o', label='Changes'
                    )
    # Customize plot
    # plt.title(f'Normalized Duplicate Count Over Iterations (Max: {len(change_indices)})')
    plt.xlabel('Iteration')
    plt.ylabel('Normalized Duplicates (%)')
    plt.legend()
    plt.grid(True)
    
    plt.savefig('plots/duplicates.png', format='png', dpi=400)
    if show:
        plt.show()
        
    duplicate_iterations = df_local.loc[df_local['occurr_count'] > 1, 'iteration'].tolist()

    return duplicate_iterations

def plot_error_progression(error_indices, max_x=0, reverse=False, show=False):
    """
    Given a list of random indices, this function generates a plot showing the progression
    of matches as a percentage of total items in the list. The x-axis is a progressive number
    from 1 to max(error_indices), and the y-axis shows the error progression in percentage.
    
    Parameters:
    error_indices (list): A list of random indices.
    reverse (bool): If True, the progression will go from 100% to 0%. If False, it will go from 0% to 100%.
    """
    
    os.makedirs("./plots", exist_ok=True)  # Non genera errore se la cartella esiste già
    
    if error_indices == []:
        print("no errors")
        with open('plots/errors_placeholder.txt', 'w') as file:
            pass
        return
        
    # Sort the list of indices
    sorted_indices = sorted(error_indices)
    # Initialize variables
    total_indices = len(sorted_indices)
    progression = []
    progression_stars = []
    # Generate a counter for each value from 1 to max(sorted_indices)
    current_count = 0
    xx = max_x+1 if max_x != 0 else max(sorted_indices)+1
    for i in range(1, xx):
        # If the index matches a value in the sorted list, increment the count
        if i in sorted_indices:
            current_count += 1
        # Append the normalized progression (percentage)
        percentage = (current_count / total_indices) * 100
        if reverse:
            percentage = 100 - percentage
        progression.append(percentage)
        if i in sorted_indices:
            progression_stars.append(percentage)
            
        
    # Plot the data
    plt.figure(figsize=(10, 6))
    
    x_values = list(range(1, xx))
    plt.plot(x_values, progression, color='b', linestyle='-', label="Error Progression interpolation")
    plt.scatter(sorted_indices, progression_stars, marker='*', color='r', linestyle='-', label=f"new Error ({total_indices} in total)")
    
    # Customize the plot
    #step= int(max(sorted_indices)/10)
    step=100
    # ticks = np.linspace(0, max(sorted_indices), num=steps)
    ticks = np.arange(0, xx + step, step)
    plt.xticks(ticks)  # generates 10 steps
    #plt.title('Normalized Error Progression')
    plt.xlabel('iteration')
    plt.ylabel('Errors to discovery (%)')
    plt.grid(True)
    plt.legend()
    
    plt.savefig('plots/errors.png', format='png', dpi=400)
    # Show the plot
    if show:
        plt.show()

if __name__ == "__main__":
    
    def test_1():
        error_indices = [20, 5, 10, 200]
        plot_error_progression(error_indices, max_x=500, reverse=False)

    def test_2():
        # EXAMPLE USAGE
        df_example = pd.DataFrame({
            'A': [1, 2, 3, 1, 2, 2, 4, 5, 1, 2, 3, 4, 5],
            'B': ['X', 'Y', 'Z', 'X', 'Y', 'Y', 'W', 'V', 'X', 'Y', 'Z', 'W', 'V']
                })
            # Create an 'iteration' column to identify the original position
        df_example = df_example.reset_index(drop=False).rename(columns={'index': 'iteration'})
        detect_duplicates(df_example, subset=['A', 'B'])

    test_1()
    #test_2()
    