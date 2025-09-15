import pandas as pd
import numpy as np

def generate_latex_table(df_good, filename='default.tex', caption="default_caption", label="default_label"):
    
    
    
    ii = "c" if "occurrences" in filename else "r"
    
    df = df_good.copy()
    if '' in df.columns:
        df = df.drop(columns=[''])
    if '_Val' in df.columns:
        df = df.drop(columns=[''])
    
    def remove_decimal_zero(x):
        """ Removes .0 from integer floats """
        return int(x) if isinstance(x, float) and x.is_integer() else x
    
    def format_number(x):
        if x=="nan" or pd.isna(x):  # Handles NaN values
            return " "  # You can replace this with an empty string or another text if preferred
        elif isinstance(x, float):
            if x.is_integer() and (abs(x) < 1000):
                return str(int(x))  # Removes .0 for integer numbers
            elif abs(x) >= 1000 or abs(x) < 0.01:
                return f"${x:.3e}$"  # Scientific notation for very large or small numbers
            else:
                return f"{x:.3f}"  # Standard format with 3 decimals
        return str(x)  # Handles other types like strings or integer numbers
    
    def is_num(val):
        pass
    
    if "Area" in df.columns:
        # Convert Area to µm² and round
        df["Area"] = df["Area"] * 1e6
        df["Area"] = round(df["Area"])
        
        # Apply formatting function
        subset=["Area", "Latency", "Power"]
        if ii=="r":
            df[subset] = df[subset].applymap(format_number)
        else:
            df = df.applymap(format_number)
            
        
        
        # Rename columns with proper units
        # df = df.rename(columns={'Area': 'Area [µm²]'})
        # df = df.rename(columns={'Latency': 'Latency [ns]'})
        # df = df.rename(columns={'Power': 'Power [mW]'})
        
        if set(subset).issubset(df.columns):  # Controlla se tutte le colonne esistono
            df = df.rename(columns={'Area': 'Area [µm²]', 'Latency': 'Latency [ns]', 'Power': 'Power [mW]'})

    scalebox_val = "0.55" if ii == "r" else "0.35"

    # Start building LaTeX table
    latex_code = r"""
\begin{table}[!ht]
    \centering
    \caption{""" + caption + r"""}
    \scalebox{""" + scalebox_val + r"""}{  % Scale the table to reduce size
        \rowcolors{2}{gray!35}{white}  % Alternate row colors
        \begin{tabular}{""" + "|" + ii + "|" + 'c|' * (len(df.columns)-1) + r"""}
        \hline
"""

    # Add column titles in bold
    latex_code += '        ' + ' & '.join([f'\\textbf{{{col.replace("_", " ")}}}' for col in df.columns]) + r' \\ \hline'
    
    df = df.reset_index(drop=True)
    # Add table data
    for i in range(len(df)):
        latex_code += '        ' + ' & '.join([str(df[col][i]) for col in df.columns]) + r' \\ ' + "\n"
    
    # Close table structure
    latex_code += r"""
        \hline
        \end{tabular}
    }
    \label{""" + label + r"""}
\end{table}
"""

    # Save the LaTeX table to a .tex file
    with open(filename, 'w') as file:
        file.write(latex_code)

    print(f"The table has been saved as '{filename}'")

def main_test():
        # Example DataFrame
    data_example = {
        'iteration': [398, 526, 6],
        'LP k handw': ['II-0', 'II-2', 'II-2'],
        'LP init': ['HU', 'II-1', 'FU'],
        'LP q': ['II-0', 'II-0', 'II-1'],
        'LP wb': ['II-1', 'HU', 'HU'],
        'outch': [16, 16, 16],
        'inch': [32, 32, 32],
        'FREQ': [1000, 800, 400],
        'Latency': [20878080.0, 26010496.0, 50392832.0],
        'Power': [13.26, 7.685, 5.032],
        'Area': [0.0836014743999999, 0.0739974743999999, 0.002]
    }

    df = pd.DataFrame(data_example)

    # Call the function with the DataFrame
    generate_latex_table(df)
    
    
def bug_test():
    df = pd.read_csv("/home/fx/Scrivania/tc_csv_data/final_ver/_final_conv/data/sub_dfs/csv/pareto_A_P_L_occurrences.csv")

    # Display the DataFrame
    print(df)

    # Check for NaN values
    print(df["inch_Val"].isna())

    def format_number(x):
        if x=="nan" or pd.isna(x):  # Handles NaN values
            return " "  # You can replace this with an empty string or another text if preferred
        elif isinstance(x, float):
            if x.is_integer() and (abs(x) < 1000):
                return str(int(x))  # Removes .0 for integer numbers
            elif abs(x) >= 1000 or abs(x) < 0.01:
                return f"${x:.3e}$"  # Scientific notation for very large or small numbers
            else:
                return f"{x:.3f}"  # Standard format with 3 decimals
        return str(x)  # Handles other types like strings or integer numbers

    df = df.applymap(format_number)

    print(df)
    
    generate_latex_table(df, filename="super.tex")
    
if __name__ == "__main__":
    bug_test()