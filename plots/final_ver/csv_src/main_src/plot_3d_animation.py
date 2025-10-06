import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import griddata
from matplotlib.animation import FuncAnimation
import pandas as pd
from tqdm import tqdm


def animate_3d_with_flags(df, colA, colL, colP, flag,
                          zoom_on_pareto=True,
                          save_path=None,
                          fps=60,
                          secs=10,
                          full_rotation=False):
    """
    Crea un'animazione 3D dei punti con flag pareto.
    - df: dataframe
    - colA, colL, colP: nomi colonne
    - flag: colonna booleana
    - zoom_on_pareto: zooma solo sui punti True
    - save_path: se None mostra l'animazione, altrimenti salva (es. "animazione.mp4")
    - fps: frame per secondo
    - secs: durata animazione
    - full_rotation: True = 360°, False = 180°
    """
    fig = plt.figure(figsize=(12, 8))
    ax = fig.add_subplot(111, projection='3d')

    # Filtra i dati
    A_flag_true = df[colA][df[flag]]
    L_flag_true = df[colL][df[flag]]
    P_flag_true = df[colP][df[flag]]

    A_flag_false = df[colA][~df[flag]]
    L_flag_false = df[colL][~df[flag]]
    P_flag_false = df[colP][~df[flag]]

    # Scatter plot
    scat1 = ax.scatter(A_flag_false, L_flag_false, P_flag_false,
                       color='blue', marker='o', label='non-pareto')
    scat2 = ax.scatter(A_flag_true, L_flag_true, P_flag_true,
                       color='orange', marker='o', label='pareto')

    # Superficie per i punti pareto
    if len(A_flag_true) >= 3:
        A_grid, L_grid = np.meshgrid(
            np.linspace(A_flag_true.min(), A_flag_true.max(), 60),
            np.linspace(L_flag_true.min(), L_flag_true.max(), 60)
        )
        P_grid = griddata((A_flag_true, L_flag_true),
                          P_flag_true, (A_grid, L_grid), method='linear')
        surf = ax.plot_surface(A_grid, L_grid, P_grid,
                               color='orange', alpha=0.3)
    else:
        surf = None

    # Zoom
    if zoom_on_pareto:
        ax.set_xlim(A_flag_true.min(), A_flag_true.max())
        ax.set_ylim(L_flag_true.min(), L_flag_true.max())
        ax.set_zlim(P_flag_true.min(), P_flag_true.max())

    ax.set_xlabel(colA)
    ax.set_ylabel(colL)
    ax.set_zlabel(colP)
    #ax.set_title('3D Animated Plot with Flags')
    ax.legend(loc="lower right")

    # Frames
    n_frames = fps * secs
    max_angle = 360 if full_rotation else 180
    frames = np.linspace(0, max_angle, n_frames)

    # Barra di progresso
    frames_tqdm = tqdm(frames, desc="Generazione animazione", unit="frame")

    def update(frame):
        ax.view_init(elev=20, azim=frame)
        return scat1, scat2, surf

    ani = FuncAnimation(fig, update,
                        frames=frames_tqdm,
                        interval=1000/fps,
                        blit=False)

    if save_path:
        ani.save(save_path, fps=fps, dpi=200)
        print(f"\n✅ Animazione salvata in {save_path}")
    else:
        plt.show()


if __name__ == "__main__":
    # Genero un dataset di esempio
    np.random.seed(42)
    n_points = 200

    df = pd.DataFrame({
        "A": np.random.uniform(0, 10, n_points),
        "L": np.random.uniform(0, 10, n_points),
        "P": np.random.uniform(0, 10, n_points)
    })

    # Flag pareto artificiale (punti vicini all'origine)
    df["pareto_flag"] = (df["A"] + df["L"] + df["P"]) < 10

    # Mostra animazione a schermo
    animate_3d_with_flags(df, "A", "L", "P", "pareto_flag",
                          zoom_on_pareto=True, secs=8, full_rotation=False)

    # Salva animazione in mp4 ad alta qualità
    animate_3d_with_flags(df, "A", "L", "P", "pareto_flag",
                          save_path="animazione.mp4",
                          fps=60, secs=12, full_rotation=True)
