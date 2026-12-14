"""
One chart style for every figure in the project.

Importing this file applies the style (fonts, gridlines, no top/right borders)
and makes the colours and helper functions below available.
"""
import matplotlib.dates as mdates
import matplotlib.pyplot as plt

# Colours
INK, MUTED, GRID = "#191919", "#666666", "#e6e6e6"       # text, secondary text, gridlines
BLUE, ORANGE, AQUA = "#257de0", "#f47230", "#00b894"     # highlight colours
GRAY, LIGHT, SHADE = "#9e9e9e", "#d4d4d4", "#f2f2f2"     # comparison lines, placebo lines, shaded areas

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Helvetica", "Helvetica Neue", "Arial", "DejaVu Sans"],   # first one found is used
    "figure.dpi": 110, "savefig.dpi": 200, "savefig.bbox": "tight", "figure.facecolor": "white",
    "font.size": 10, "axes.titlesize": 12, "axes.titleweight": "bold", "axes.titlelocation": "left",
    "axes.titlepad": 24, "axes.labelcolor": MUTED, "axes.labelsize": 9,
    "axes.edgecolor": GRID, "axes.linewidth": 0.8, "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "axes.grid.axis": "y", "grid.color": GRID, "grid.linewidth": 0.8,
    "xtick.color": MUTED, "ytick.color": MUTED, "xtick.labelsize": 9, "ytick.labelsize": 9,
    "xtick.major.size": 0, "ytick.major.size": 0, "lines.linewidth": 2,
    "legend.frameon": False, "legend.fontsize": 9,
})


def mark_law(ax, law, post_start, text=True):
    """Mark the law date with a line and shade the dropped months (law to post_start)."""
    ax.axvspan(law, post_start, color=SHADE, zorder=0, lw=0)
    ax.axvline(law, color=MUTED, lw=0.9, zorder=1)
    if text:
        ax.annotate("FARE Act", xy=(law, 1), xycoords=("data", "axes fraction"), xytext=(-5, -2),
                    textcoords="offset points", ha="right", va="top", fontsize=8, color=MUTED)


def year_axis(ax):
    """Label the x-axis with years only."""
    ax.xaxis.set_major_locator(mdates.YearLocator())
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))


def label_end(ax, s, text, color, dy=0):
    """Label a line directly at its right end, instead of using a legend."""
    ax.annotate(text, xy=(s.index[-1], s.iloc[-1]), xytext=(6, dy), textcoords="offset points",
                va="center", fontsize=9, color=color, fontweight="bold")


def subtitle(ax, text):
    """Grey subtitle line under the chart title."""
    ax.text(0, 1.02, text, transform=ax.transAxes, fontsize=9, color=MUTED, va="bottom")
