import numpy as np
import matplotlib.pyplot as plt

from .plot_3d_animation import animate_3d_with_flags


def plot_3d_with_flags(df, colA, colL, colP, flag, zoom_on_pareto=True, with_video=False, save_path=False):
    # input()
    if with_video and (save_path != False):
        animate_3d_with_flags(df, colA, colL, colP, flag, zoom_on_pareto, save_path=save_path)


    fig = plt.figure(figsize=(10, 6))
    ax = fig.add_subplot(111, projection='3d')

    # Filtra i dati basati sul flag
    A_flag_true = df[colA][df[flag]]
    L_flag_true = df[colL][df[flag]]
    P_flag_true = df[colP][df[flag]]

    A_flag_false = df[colA][~df[flag]]
    L_flag_false = df[colL][~df[flag]]
    P_flag_false = df[colP][~df[flag]]

    # Crea scatter plot per i punti con flag = False
    ax.scatter(A_flag_false, L_flag_false, P_flag_false, color='blue', marker='o', label='non-pareto')

    # Crea scatter plot per i punti con flag = True
    ax.scatter(A_flag_true, L_flag_true, P_flag_true, color='orange', marker='o', label='pareto')

    # Crea una superficie per i punti con flag = True
    if len(A_flag_true) >= 3:
        # Genera una griglia per l'interpolazione
        A_grid, L_grid = np.meshgrid(np.linspace(A_flag_true.min(), A_flag_true.max(), 60), 
                                        np.linspace(L_flag_true.min(), L_flag_true.max(), 60))
        
        # Interpolazione lineare per la superficie
        from scipy.interpolate import griddata
        P_grid = griddata((A_flag_true, L_flag_true), P_flag_true, (A_grid, L_grid), method='linear')

        # Plot della superficie
        ax.plot_surface(A_grid, L_grid, P_grid, color='orange', alpha=0.5)

    if zoom_on_pareto:
        # Calcola i limiti per il grafico zoomato
        ax.set_xlim(A_flag_true.min(), A_flag_true.max())
        ax.set_ylim(L_flag_true.min(), L_flag_true.max())
        ax.set_zlim(P_flag_true.min(), P_flag_true.max())

    ax.set_xlabel(colA)
    ax.set_ylabel(colL)
    ax.set_zlabel(colP)
    ax.set_title('3D Plot with Flags')
    ax.legend()
    plt.show()
