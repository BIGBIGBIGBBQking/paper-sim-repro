# -*- coding: utf-8 -*-
"""Reusable publication-grade plotting style (aligned with modelviz-skill)."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.interpolate import PchipInterpolator

# Unified academic palette
C_NAVY = "#1B4F8A"      # Primary: This Work
C_RED = "#C0392B"       # Reference Paper / Secondary
C_GREEN = "#2E7D32"     # Target / Threshold Line
C_AMBER = "#D97706"     # Variant / Ablation
C_TEAL = "#0E7490"      # Auxiliary Curve
C_PURPLE = "#6D4C9F"    # Fourth Series
C_GRAY = "#555555"      # Design Point / Annotations
C_GRID = "#DCE1E8"      # Subtle Dashed Grid


def apply_style(cjk=True):
    fonts = ["Microsoft YaHei", "SimHei", "DejaVu Sans"] if cjk else ["Times New Roman", "DejaVu Serif"]
    plt.rcParams.update({
        "font.family": "sans-serif" if cjk else "serif",
        "font.sans-serif" if cjk else "font.serif": fonts,
        "mathtext.fontset": "stix",
        "axes.unicode_minus": False,
        "font.size": 10,
        "axes.titlesize": 11,
        "axes.titleweight": "bold",
        "axes.labelsize": 10.5,
        "xtick.labelsize": 9.5,
        "ytick.labelsize": 9.5,
        "legend.fontsize": 9.5,
        "axes.linewidth": 1.0,
        "axes.edgecolor": "#222222",
        "xtick.direction": "in",
        "ytick.direction": "in",
        "xtick.top": True,
        "ytick.right": True,
        "xtick.major.width": 0.9,
        "ytick.major.width": 0.9,
        "xtick.major.size": 4.2,
        "ytick.major.size": 4.2,
        "xtick.minor.visible": True,
        "ytick.minor.visible": True,
        "xtick.minor.width": 0.6,
        "ytick.minor.width": 0.6,
        "xtick.minor.size": 2.2,
        "ytick.minor.size": 2.2,
        "grid.color": C_GRID,
        "grid.linestyle": "--",
        "grid.linewidth": 0.6,
        "grid.alpha": 0.85,
        "savefig.dpi": 300,
        "savefig.facecolor": "white",
        "figure.facecolor": "white",
    })


def smooth_xy(x, y, n=300):
    x, y = np.asarray(x, float), np.asarray(y, float)
    idx = np.argsort(x)
    x, y = x[idx], y[idx]
    if len(x) < 4:
        return x, y
    xs = np.linspace(x.min(), x.max(), n)
    return xs, PchipInterpolator(x, y)(xs)


def plot_curve_with_markers(ax, x, y, color=C_NAVY, marker="o", label=None,
                            design_x=None, smooth=True, lw=2.0, ms=6.0, zorder=4):
    x, y = np.asarray(x, float), np.asarray(y, float)
    if smooth and len(x) >= 4:
        xs, ys = smooth_xy(x, y)
        ax.plot(xs, ys, color=color, lw=lw, zorder=zorder)
        ax.plot(x, y, linestyle="None", marker=marker, color=color,
                mfc="white", mec=color, mew=1.5, ms=ms, zorder=zorder + 1)
    else:
        ax.plot(x, y, color=color, lw=lw, marker=marker,
                mfc="white", mec=color, mew=1.5, ms=ms, zorder=zorder)
    if design_x is not None:
        m = np.isclose(x, design_x, atol=1e-3)
        if np.any(m):
            ax.plot(x[m], y[m], linestyle="None", marker=marker, color=color,
                    mfc=color, mec=color, mew=1.5, ms=ms + 0.6, zorder=zorder + 2)
    if label:
        ax.plot([], [], color=color, lw=lw, marker=marker,
                mfc="white", mec=color, mew=1.5, ms=ms, label=label)


def save_pub(fig, out_dir, name, vector=False):
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    p_png = out_dir / f"{name}.png"
    fig.savefig(p_png, dpi=300, bbox_inches="tight", pad_inches=0.08)
    if vector:
        fig.savefig(out_dir / f"{name}.pdf", bbox_inches="tight", pad_inches=0.08)
    plt.close(fig)
    return p_png
