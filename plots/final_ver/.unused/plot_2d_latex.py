import matplotlib.pyplot as plt
from matplotlib.ticker import AutoMinorLocator, LogFormatter
import numpy as np
import pandas as pd
import os
from helpers import humanizer



def plot_external_conditional(df, col_name_1, col_name_2, col_name_3=None, col_flag=None,col_color=None , zoom_on_pareto="all", show_plot=True, save_path=None, loglog=False, latency_col_name="", ALP_col_name="", interpol=True):
        
    units={ latency_col_name : "ns", "Power" : "mw", "Area" : "um^2" }
    col1 = df[col_name_1]
    col2 = df[col_name_2]
    # if col_name_3 != None:        # unused col3??
    #     col3 = df[col_name_3]

    #if loglog:
    #    col1 = np.log10(df[col_name_1])
    #    col2 = np.log10(df[col_name_2])
    #    if col_name_3 != None:
    #        col3 = np.log10(df[col_name_3])
    
    flag = df[col_flag]
    flag_pareto = df[ALP_col_name]
    
    plt.figure(figsize=(8, 6))  # Imposta la dimensione della figura

    # Filtra i dati basati sul 
    
    #col1_flag0 = col1[flag_pareto == 0]
    #col2_flag0 = col2[flag_pareto == 0]
    
    #col1_flag0 = col1[(flag == 0) & (flag_pareto == 0)]
    #col2_flag0 = col2[(flag == 0) & (flag_pareto == 0)]
    
    col1_flag0 = col1
    col2_flag0 = col2
    
    col1_flag1 = col1[flag == 1]
    col2_flag1 = col2[flag == 1]
    
    col1_flag_pareto1 = col1[flag_pareto == 1]
    col2_flag_pareto1 = col2[flag_pareto == 1]
    
    # print(f" other paretos: {col1_flag_pareto1}")
    #plt.grid(True, which="both", linewidth=0.5)  # Aggiungi una griglia
    plt.grid(True, which="major", linewidth=0.5, zorder=0)  # Aggiungi una griglia
    plt.grid(True, which="minor", linewidth=0.2, zorder=0)  # Aggiungi una griglia
    if col_color is not None:
        #colors_flag0 = df[col_color][flag_pareto == 0]
        colors_flag0 = df[col_color]
        cmap="rainbow"   # else viridris
        
        # print normal points : not specific pareto either global pareto
        scatter0 = plt.scatter(col1_flag0, col2_flag0, c=colors_flag0, facecolors='none', cmap=cmap, marker='o', label=humanizer(f'points({len(col1_flag0)})'), zorder=3)
        
        # print specific pareto points
        #scatter1a = plt.scatter(col1_flag1, col2_flag1, c=colors_flag1, cmap='viridis', marker='x', label=f'pareto({len(col1_flag1)})')
        #scatter1b = plt.scatter(col1_flag1, col2_flag1,s=80, facecolors='none', edgecolors='r', label=f'pareto AL({len(col1_flag1)})')
        scatter1c = plt.scatter(col1_flag1, col2_flag1,marker="x", facecolors='black', linewidths=0.5, label=humanizer(f'{col_flag}({len(col1_flag1)})'), zorder=3)  # noqa: F841
        
        # print global pareto
        #scatter2a = plt.scatter(col1_flag_pareto1, col2_flag_pareto1, marker="*", facecolors='none', edgecolors='black', label=f'pareto ALP({len(col1_flag_pareto1)})')
        scatter2b = plt.scatter(col1_flag_pareto1, col2_flag_pareto1, s=80, facecolors='none', linewidths=0.5, edgecolors='k', label=humanizer(f'pareto ALP({len(col1_flag_pareto1)})'), zorder=3)  # noqa: F841
        
        if interpol:
            x_data = list(col1_flag1)
            y_data = list(col2_flag1)
            points = list(zip(x_data, y_data))
            sorted_points = sorted(points, key=lambda point: point[0])

            sorted_x = [point[0] for point in sorted_points]
            sorted_y = [point[1] for point in sorted_points]

            plt.plot(sorted_x, sorted_y, linewidth=0.8, color='black', label=f'{col_flag}({len(sorted_x)})', zorder=3)
        
        # TODO if selezionabile per ripristinare colorbar
        # plt.colorbar(scatter0, label=col_color)  # Aggiungi una barra dei colori
    else:
        plt.scatter(col1_flag0, col2_flag0, color='blue', marker='o', label=f'non-pareto({len(col1_flag0)})', zorder=3)
        plt.scatter(col1_flag1, col2_flag1, color='red', marker='x', label=f'pareto({len(col1_flag1)})', zorder=3)
    
    if zoom_on_pareto:
        zf_x = 0.15
        zf_y = 0.15
        
        if zoom_on_pareto == "pareto_APL":
            # evaluates limits on graph, based on cols col1_flag_pareto1
            x_min, x_max = col1_flag_pareto1.min(), col1_flag_pareto1.max()
            y_min, y_max = col2_flag_pareto1.min(), col2_flag_pareto1.max()
            pass
        
        elif zoom_on_pareto == "pareto" :
            # evaluates limits on graph, based on cols col1_flag1
            x_min, x_max = col1_flag1.min(), col1_flag1.max()
            y_min, y_max = col2_flag1.min(), col2_flag1.max()
        elif zoom_on_pareto == "all":
            x_min, x_max = col1_flag0.min(), col1_flag0.max()
            y_min, y_max = col2_flag0.min(), col2_flag0.max()
        else :
            print("error zoom")
            x_min, x_max = col1_flag0.min(), col1_flag0.max()
            y_min, y_max = col2_flag0.min(), col2_flag0.max()
            
        #if zoom_on_pareto != "all":
        plt.xlim(x_min*(1-zf_x), x_max*(1+zf_x))
        plt.ylim(y_min*(1-zf_y), y_max*(1+zf_y))
        
        # print(x_min, x_max, y_min, y_max)
        # print(len(col1_flag0), len(col1_flag1), len(col1_flag_pareto1))

    plt.xlabel(f"{col_name_1} [{units[col_name_1]}] log:{loglog}" )  # Imposta l'etichetta dell'asse X
    plt.ylabel(f"{col_name_2} [{units[col_name_2]}] log:{loglog}" )  # Imposta l'etichetta dell'asse X
    # TODO title restore
    #plt.title(f'{col_name_1} vs {col_name_2}, zoom : {zoom_on_pareto} points, log : {loglog}')  # Imposta il titolo del grafico
    
    if loglog:
        plt.xscale("log")
        plt.yscale("log")
    
    # plt.legend()  # adds legend
    plt.legend(loc='upper right')

    
    def my_fix():
        ax = plt.gca()
        
        fix_table = [
                    [ 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 ],           # for 0, visualized
                    [ 0, 1, 2, 3, 4, 5, 6, 7, 8 ],           # for 1, visualized
                    [ 2, 4, 6, 8 ],
                    [],
                    [],
                ]
        
        # Get current limits after zoom
        x_min, x_max = ax.get_xlim()
        y_min, y_max = ax.get_ylim()

        # Get minor tick positions
        minor_ticks_x = ax.xaxis.get_minorticklocs()
        minor_ticks_y = ax.yaxis.get_minorticklocs()

        # Filter visible minor ticks (within current limits)
        minor_ticks_x_visible = [tick for tick in minor_ticks_x if x_min <= tick <= x_max]
        minor_ticks_y_visible = [tick for tick in minor_ticks_y if y_min <= tick <= y_max]

        # Set formatter for minor ticks as logarithmic
        ax.xaxis.set_minor_formatter(LogFormatter(base=10.0))  # LogFormatter for X axis
        ax.yaxis.set_minor_formatter(LogFormatter(base=10.0))  # LogFormatter for Y axis

        # Add minor ticks locator (if necessary)
        ax.xaxis.set_minor_locator(AutoMinorLocator(4))  # Defines how many minor ticks for the X axis
        ax.yaxis.set_minor_locator(AutoMinorLocator(4))  # Defines how many minor ticks for the Y axis
        
        major_ticks_x = ax.xaxis.get_majorticklocs()
        # Filter visible major ticks for the X axis
        major_ticks_x_visible = [tick for tick in major_ticks_x if x_min <= tick <= x_max]

        # Get major ticks for the Y axis
        major_ticks_y = ax.yaxis.get_majorticklocs()
        # Filter visible major ticks for the Y axis
        major_ticks_y_visible = [tick for tick in major_ticks_y if y_min <= tick <= y_max]

        # Print the number of visible major ticks for each axis
        # print(f'Number of visible major ticks on the x-axis: {len(major_ticks_x_visible)}')
        # print(f'Number of visible major ticks on the y-axis: {len(major_ticks_y_visible)}')


        # Function to format minor ticks in 1.2 x 10^2 LaTeX format
        def scientific_notation_latex(x, nticks):
            """Returns a string in the '1.2 * 10^2' format in LaTeX."""
            if x == 0:
                return '0'
            exponent = int(np.floor(np.log10(x)))
            mantissa = x / 10**exponent
            # Use LaTeX format to display the result as '1.2 * 10^2'
            
            mm = int(mantissa)
            if nticks >= len(fix_table):  # Aggiungi questa condizione
                nticks = len(fix_table) - 1  # Limita nticks al valore massimo valido
        
            if mm not in fix_table[nticks]:
                return ""
            return f'${mantissa:.1f} \\times 10^{{{exponent}}}$'   # add //times to see x, not x

        # Generate labels for visible minor ticks (scientific notation in LaTeX)
        minor_labels_x = [scientific_notation_latex(tick, len(major_ticks_x_visible)) for tick in minor_ticks_x_visible]
        minor_labels_y = [scientific_notation_latex(tick, len(major_ticks_y_visible)) for tick in minor_ticks_y_visible]

        # Add only visible minor ticks and labels
        ax.set_xticks(minor_ticks_x_visible, minor=True)
        ax.set_yticks(minor_ticks_y_visible, minor=True)

        # Set labels only for visible minor ticks
        ax.set_xticklabels(minor_labels_x, minor=True)
        ax.set_yticklabels(minor_labels_y, minor=True)

        # Show visible minor ticks and labels with appropriate size
        ax.tick_params(axis='x', which='minor', labelsize=8, labelrotation=45)
        ax.tick_params(axis='y', which='minor', labelsize=8, labelrotation=45)
        
        # Update figure for saving
        plt.draw()
        
    my_fix()


    if save_path:
        path=f"{save_path}/vs"
        file_path = f"{path}/{col_name_1}_vs_{col_name_2}_zm_{zoom_on_pareto}_log_{loglog}.png"
        if not os.path.exists(path): 
            os.makedirs(path)

        plt.savefig(f"{file_path}", bbox_inches='tight', dpi=300)
        print(f'Graph saved in : {file_path}')
    
    if show_plot:
        plt.show()  # Mostra il grafico
    
def test_plot_external_conditional():
    # Creazione di un DataFrame di test con dati casuali
    np.random.seed(42)  # Per riproducibilità
    num_samples = 100
    
    df = pd.DataFrame({
        "Latency": np.random.uniform(1e2, 1e5, num_samples),  # Valori casuali tra 100 e 100000 ns
        "Power": np.random.uniform(10, 1000, num_samples),  # Valori casuali tra 10 e 1000 mW
        "Area": np.random.uniform(1e3, 1e6, num_samples),  # Valori casuali tra 1000 e 1000000 um^2
        "Pareto_Flag": np.random.choice([0, 1], num_samples, p=[0.8, 0.2]),  # 20% dei punti sono pareto
        "ALP_Flag": np.random.choice([0, 1], num_samples, p=[0.9, 0.1]),  # 10% sono global pareto
        "Color": np.random.rand(num_samples)  # Colore casuale per scatter plot
    })

    # Chiamata alla funzione con parametri standard
    plot_external_conditional(
        df=df,
        col_name_1="Latency",
        col_name_2="Power",
        col_name_3="Area",
        col_flag="Pareto_Flag",
        col_color="Color",
        zoom_on_pareto="all",
        show_plot=True,
        save_path=None,
        loglog=False,
        latency_col_name="Latency",
        ALP_col_name="ALP_Flag",
        interpol=True
    )

# Esegui il test
test_plot_external_conditional()