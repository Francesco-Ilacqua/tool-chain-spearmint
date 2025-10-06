#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")  # backend headless
import matplotlib.pyplot as plt
from tqdm import tqdm
import shutil


def humanizer(aa):
    return aa

def is_dominated(new_point, paretos):
    """
    Returns True if new_point is dominated by any point in paretos.
    A point A dominates B if:
        A[0] <= B[0] and A[1] <= B[1]  (assuming we minimize both axes)
        and (A[0] < B[0] or A[1] < B[1])
    """
    x_new, y_new = new_point
    for (x_p, y_p) in paretos:
        if (x_p <= x_new and y_p <= y_new) and (x_p < x_new or y_p < y_new):
            return True  # new_point is dominated by (x_p, y_p)
    return False  # not dominated by any

def update_pareto_front(paretos, new_point):
    """
    Update the Pareto front with a new point.
    - Add the new point if it is not dominated.
    - Remove points that are now dominated by it.
    """
    # If dominated → nothing to do
    if is_dominated(new_point, paretos):
        return paretos

    # Keep only points not dominated by new_point
    new_paretos = [
        p for p in paretos
        if not ((new_point[0] <= p[0] and new_point[1] <= p[1]) and
                (new_point[0] < p[0] or new_point[1] < p[1]))
    ]

    # Append the new point
    new_paretos.append(new_point)
    return new_paretos

def plot_external_conditional(df, col_name_1, col_name_2, col_name_3=None,
                              col_flag=None, col_color="iteration", zoom_on_pareto="all",
                              show_plot=True, save_path=None, loglog=False,
                              latency_col_name="", ALP_col_name="", interpol=True,
                              x_lim=None, y_lim=None, frame_idx=None, paretos=None):
    """
    Disegna scatter 2D con evidenza punti Pareto stepwise
    """
    # Subset in base al frame_idx
    if frame_idx is not None:
        df = df.iloc[:frame_idx]

    # Etichette unità
    units = {
        latency_col_name: "ns",
        "Power": "mw",
        "Area": "um^2"
    }

    if frame_idx != None:
        #new_point  = (df.iloc[frame_idx][col_name_1], df.iloc[frame_idx][col_name_2])
        new_point = (df.iloc[int(frame_idx) - 1][col_name_1], df.iloc[int(frame_idx) - 1][col_name_2])
        paretos = update_pareto_front(paretos, new_point=new_point)

    col1 = df[col_name_1]
    col2 = df[col_name_2]

    # Flags (se presenti)
    flag = df[col_flag] if col_flag in df.columns else pd.Series([0]*len(df))
    flag_pareto = df[ALP_col_name] if ALP_col_name in df.columns else pd.Series([0]*len(df))

    plt.figure(figsize=(16, 9))

    # --- Scatter base
    if col_color is not None and col_color in df.columns:
        colors = df[col_color]
        scatter0 = plt.scatter(col1, col2, c=colors, cmap="rainbow",
                               marker='o', label=f'points({len(col1)})', zorder=3)
        plt.colorbar(scatter0, label=col_color)
    else:
        plt.scatter(col1, col2, c='gray', marker='o', label=f'points({len(col1)})', zorder=3)

    # --- Subset flag
    col1_flag1 = col1[flag == 1]
    col2_flag1 = col2[flag == 1]
    if len(col1_flag1) > 0:
        plt.scatter(col1_flag1, col2_flag1, marker="x", c="black",
                    label=f"{col_flag}({len(col1_flag1)})", zorder=4)

    # --- Subset Pareto ALP
    col1_pareto = col1[flag_pareto == 1]
    col2_pareto = col2[flag_pareto == 1]
    if len(col1_pareto) > 0:
        plt.scatter(col1_pareto, col2_pareto, s=80, facecolors='none', edgecolors='k',
                    linewidths=0.8, label=f'pareto ALP({len(col1_pareto)})', zorder=5)

    # --- Interpolazione lineare
    if paretos ==  None:
        if interpol and len(col1_flag1) > 1:
            sorted_points = sorted(zip(col1_flag1, col2_flag1), key=lambda p: p[0])
            xs, ys = zip(*sorted_points)
            plt.plot(xs, ys, linewidth=0.8, color='black', zorder=2)
    else:
        if interpol and len(col1_flag1) > 1:
            # Usa i punti del fronte Pareto già raccolti
            pareto_front = sorted(zip(col1_flag1, col2_flag1), key=lambda p: p[0])
            xs, ys = zip(*pareto_front)
            plt.plot(xs, ys, color='black', linewidth=1.2, zorder=4, label="Pareto Front")

    # --- Zoom/scale
    if zoom_on_pareto == "fixed" and x_lim and y_lim:
        plt.xlim(x_lim)
        plt.ylim(y_lim)
    elif zoom_on_pareto == "all":
        plt.xlim(col1.min(), col1.max())
        plt.ylim(col2.min(), col2.max())

    # --- Assi e titoli
    plt.xlabel(f"{col_name_1} [{units.get(col_name_1,'')}] ")
    plt.ylabel(f"{col_name_2} [{units.get(col_name_2,'')}] ")
    #plt.title(f"{col_name_1} vs {col_name_2}, zoom:{zoom_on_pareto}, log:{loglog}")

    if loglog:
        plt.xscale("log")
        plt.yscale("log")

    plt.legend(loc="upper right")

    # --- Salvataggio
    if save_path:
        os.makedirs(save_path, exist_ok=True)
        out_file = os.path.join(save_path, f"frame_{frame_idx:04d}.png" if frame_idx else "plot.png")
        plt.savefig(out_file, dpi=300)
    if show_plot:
        plt.show()

    plt.close()


def animate_pareto_stepwise(df, col_name_1, col_name_2, col_flag, ALP_col_name,
                            outdir="frames2d", video_name="animazione2d.mp4",
                            fps=30, hold_secs=2):
    """
    Genera animazione stepwise dei punti pareto
    """
    n_frames = len(df)
    #xlim = (df[col_name_1].min(), df[col_name_1].max())
    #ylim = (df[col_name_2].min(), df[col_name_2].max())

    flag = df[col_flag]
    # xlim = (df[col_name_1][flag == 1].min(), df[col_name_1][flag == 1].max())
    # ylim = (df[col_name_2][flag == 1].min(), df[col_name_2][flag == 1].max())
    xlim = (df[col_name_1][flag == 1].min()*0.75, df[col_name_1][flag == 1].max()*1.25)
    ylim = (df[col_name_2][flag == 1].min()*0.75, df[col_name_2][flag == 1].max()*1.25)

    print(f"🎞 Genero {n_frames} frame...")
    
    paretos  = []

    for i in tqdm(range(1, n_frames+1), desc="Rendering"):

        plot_external_conditional(df, col_name_1, col_name_2,
                                  col_flag=col_flag, ALP_col_name=ALP_col_name,
                                  zoom_on_pareto="fixed", show_plot=False,
                                  save_path=outdir, loglog=True,
                                  latency_col_name="Latency",
                                  x_lim=xlim, y_lim=ylim,
                                  frame_idx=i, paretos=paretos)

    # Duplica ultimo frame
    last_frame = os.path.join(outdir, f"frame_{n_frames:04d}.png")
    for extra in range(fps * hold_secs):
        shutil.copy(last_frame, os.path.join(outdir, f"frame_{n_frames+extra+1:04d}.png"))

    total_frames = n_frames + fps * hold_secs
    print(f"📽 Totale: {total_frames} frame")

    # --- Export video
    if video_name.endswith(".mp4"):
        cmd = f"ffmpeg -y -framerate {fps} -i {outdir}/frame_%04d.png -c:v libx264 -pix_fmt yuv420p -frames:v {total_frames} {video_name}"
    elif video_name.endswith(".gif"):
        cmd = f"ffmpeg -y -framerate {fps} -i {outdir}/frame_%04d.png {video_name}"
    else:
        print("❌ Estensione non supportata (usa .mp4 o .gif)")
        return

    os.system(cmd)
    print(f"✅ Animazione salvata in {video_name}")
    shutil.rmtree(outdir, ignore_errors=True)


def animate_pareto_stepwise_2(df, col_name_1, col_name_2, col_flag, ALP_col_name,
                            outdir="frames2d", video_name="animazione2d.mp4",
                            fps=30, video_duration=None, hold_secs=2):
    """
    Genera animazione stepwise dei punti pareto.
    Se `video_duration` è specificato, la durata totale sarà quella (in secondi).
    """
    n_frames = len(df)
    flag = df[col_flag]
    xlim = (df[col_name_1][flag == 1].min()*0.75, df[col_name_1][flag == 1].max()*1.25)
    ylim = (df[col_name_2][flag == 1].min()*0.75, df[col_name_2][flag == 1].max()*1.25)

    print(f"🎞 Genero {n_frames} frame base...")

    paretos = []

    # --- Calcolo tempo per frame ---
    if video_duration is not None:
        # tempo totale desiderato meno eventuale pausa finale
        effective_duration = max(video_duration - hold_secs, 0)
        total_video_frames = int(video_duration * fps)
        step = n_frames / (effective_duration * fps)
        frame_indices = [int(i * step) + 1 for i in range(int(effective_duration * fps))]
        frame_indices = [min(i, n_frames) for i in frame_indices]
    else:
        # Default: un frame per riga
        frame_indices = range(1, n_frames + 1)

    # --- Genera frame progressivi ---
    for idx in tqdm(frame_indices, desc="Rendering"):
        plot_external_conditional(df, col_name_1, col_name_2,
                                  col_flag=col_flag, ALP_col_name=ALP_col_name,
                                  zoom_on_pareto="fixed", show_plot=False,
                                  save_path=outdir, loglog=True,
                                  latency_col_name="Latency",
                                  x_lim=xlim, y_lim=ylim,
                                  frame_idx=idx, paretos=paretos)

    # --- Duplica ultimo frame per la pausa finale ---
    last_frame = os.path.join(outdir, f"frame_{frame_indices[-1]:04d}.png")
    for extra in range(fps * hold_secs):
        shutil.copy(last_frame, os.path.join(outdir, f"frame_{len(frame_indices)+extra+1:04d}.png"))

    total_frames = len(frame_indices) + fps * hold_secs
    print(f"📽 Totale: {total_frames} frame ({total_frames / fps:.1f} s)")

    # --- Esporta video ---
    if video_name.endswith(".mp4"):
        # cmd = f"ffmpeg -y -framerate {fps} -i {outdir}/frame_%04d.png -c:v libx264 -pix_fmt yuv420p -frames:v {total_frames} {video_name}"
        cmd = ( f"ffmpeg -y -loglevel quiet -hide_banner " f"-framerate {fps} -i {outdir}/frame_%04d.png " f"-c:v libx264 -pix_fmt yuv420p -frames:v {total_frames} {video_name}")
    elif video_name.endswith(".gif"):
        cmd = f"ffmpeg -y -framerate {fps} -i {outdir}/frame_%04d.png {video_name}"
    else:
        print("❌ Estensione non supportata (usa .mp4 o .gif)")
        return

    os.system(cmd)
    print(f"✅ Animazione salvata in {video_name}")
    shutil.rmtree(outdir, ignore_errors=True)

if __name__ == "__main__":

    # --- Esempio con file reale (se presente) ---
    if os.path.exists("giannifer.csv"):

        df_real = pd.read_csv("giannifer.csv")

        
        #plot_external_conditional(df_real, col_name_1='Power', col_name_2='Latency',
        #                            col_name_3="Area", col_flag="pareto_Latency_Power",
        #                            col_color="iteration", zoom_on_pareto="all",
        #                            show_plot=False, save_path="./temp_real", loglog=True,
        #                            latency_col_name="Latency", ALP_col_name="pareto_A_P_L")
        
        
        animate_pareto_stepwise(df_real, col_name_1="Power", col_name_2="Latency",
                                col_flag="pareto_Latency_Power", ALP_col_name="pareto_A_P_L",
                                outdir="frames2d_real", video_name="real.mp4",
                                fps=60, hold_secs=2)
