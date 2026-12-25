"""The common look of all figures in the book.

Diagrams are drawn on a canvas on which one unit is one millimetre on paper.
The text block of the book is 140 mm wide, so a figure that is included with
[width=\\textwidth] is drawn 140 units wide and needs no scaling.
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch, Rectangle

OUT = Path(__file__).resolve().parent.parent
TEXT_WIDTH = 140
MM = 1 / 25.4
PT = 72 / 25.4                      # points per millimetre

plt.rcParams.update({
    "font.family": ["Source Sans Pro", "Open Sans", "DejaVu Sans"],
    "font.size": 8.5,
    "mathtext.fontset": "dejavusans",
    "pdf.fonttype": 42,
    "axes.linewidth": 0.6,
    "lines.solid_capstyle": "round",
    "lines.solid_joinstyle": "round",
})

INK, INK2, LINE, GRID = "#191919", "#555555", "#8a8a8a", "#e2e2e2"

# What a colour means, everywhere in the book. (line, fill)
KIND = {
    "blue":   ("#257de0", "#e4effc"),   # no deadline: panel, planning, controller
    "orange": ("#f47230", "#fdeadf"),   # strict clock: the real-time part
    "aqua":   ("#00b894", "#dcf5ef"),   # hardware: drives, motors, sensors
    "red":    ("#ec4647", "#fde4e4"),   # safety and faults
    "violet": ("#6a4ce2", "#ebe7fb"),   # the thing the figure is about
    "gray":   ("#8a8a8a", "#f2f2f2"),   # everything else
    "white":  ("#8a8a8a", "#ffffff"),
}
BLUE, ORANGE, AQUA, YELLOW, MAGENTA = "#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac"
RED, VIOLET = "#ec4647", "#6a4ce2"


# ------------------------------------------------------------------ diagrams
def canvas(height, width=1.0):
    """An empty sheet; width is a fraction of the text width, height is in mm."""
    w = TEXT_WIDTH * width
    fig = plt.figure(figsize=(w * MM, height * MM))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set(xlim=(0, w), ylim=(0, height))
    ax.axis("off")
    return fig, ax


def text(ax, x, y, s, size=8, color=INK2, ha="center", va="center", **kw):
    return ax.text(x, y, s, fontsize=size, color=color, ha=ha, va=va, linespacing=1.15, **kw)


def box(ax, x, y, w, h, label="", kind="gray", size=8.5, bold=False, sub=None, r=1.3, lw=0.9, dashed=False):
    """A rounded box with its lower left corner at x, y."""
    line, fill = KIND[kind]
    ax.add_patch(FancyBboxPatch((x + r, y + r), w - 2 * r, h - 2 * r, boxstyle=f"round,pad={r}",
                                fc=fill, ec=line, lw=lw, ls="--" if dashed else "-", zorder=3))
    cx, cy = x + w / 2, y + h / 2
    shift = 1.75 if sub else 0
    text(ax, cx, cy + shift, label, size, INK, weight="bold" if bold else "normal", zorder=5)
    if sub:
        text(ax, cx, cy - 1.9, sub, size - 1.3, INK2, zorder=5)
    return cx, cy


def area(ax, x, y, w, h, title="", kind="blue", size=8, at="top", r=2.0):
    """A large pale region behind other elements."""
    line, fill = KIND[kind]
    ax.add_patch(FancyBboxPatch((x + r, y + r), w - 2 * r, h - 2 * r, boxstyle=f"round,pad={r}",
                                fc=fill, ec="none", alpha=0.55, zorder=0))
    ty, va = (y + h - 1.6, "top") if at == "top" else (y + 1.6, "bottom")
    text(ax, x + 2.4, ty, title, size, INK2, ha="left", va=va, weight="bold", zorder=1)


def arrow(ax, a, b, color=INK2, lw=1.1, both=False, rad=0.0, dashed=False, head=2.2, z=4):
    style = "<|-|>" if both else "-|>"
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle=f"{style},head_length={head * PT / 2:.2f},head_width={head * PT / 4.2:.2f}",
                                 mutation_scale=1, shrinkA=0, shrinkB=0, lw=lw, color=color,
                                 connectionstyle=f"arc3,rad={rad}", ls=(0, (3, 2)) if dashed else "-",
                                 joinstyle="miter", capstyle="butt", zorder=z))


def path(ax, points, color=INK2, lw=1.1, dashed=False, head=None, z=2):
    """A line with corners; with head=True it ends in an arrow."""
    xs, ys = zip(*points)
    if head:
        ax.plot(xs[:-1], ys[:-1], color=color, lw=lw, ls=(0, (3, 2)) if dashed else "-", zorder=z, solid_capstyle="butt")
        arrow(ax, points[-2], points[-1], color, lw, dashed=dashed, z=z)
    else:
        ax.plot(xs, ys, color=color, lw=lw, ls=(0, (3, 2)) if dashed else "-", zorder=z, solid_capstyle="butt")


def dot(ax, x, y, r=1.0, color=INK, ring=True, z=6):
    if ring:
        ax.add_patch(Circle((x, y), r + 0.45, fc="white", ec="none", zorder=z))
    ax.add_patch(Circle((x, y), r, fc=color, ec="none", zorder=z + 0.1))


def rect(ax, x, y, w, h, fc, ec="none", lw=0.8, z=3, **kw):
    ax.add_patch(Rectangle((x, y), w, h, fc=fc, ec=ec, lw=lw, zorder=z, **kw))


def links(ax, pts, width=4.2, fc="#d3dbe4", ec="#66727f", z=4, alpha=1.0, joint=True):
    """A robot arm: a chain of thick links with a round joint at every point but the last."""
    xs, ys = zip(*pts)
    ax.plot(xs, ys, color=ec, lw=(width + 0.7) * PT, zorder=z, alpha=alpha, solid_capstyle="round")
    ax.plot(xs, ys, color=fc, lw=(width - 0.3) * PT, zorder=z + 0.1, alpha=alpha, solid_capstyle="round")
    if joint:
        for x, y in pts[:-1]:
            ax.add_patch(Circle((x, y), width * 0.33, fc="white", ec=ec, lw=0.9, zorder=z + 0.2, alpha=alpha))


# ------------------------------------------------------------------ charts
def plot(fig, x, y, w, h):
    """A set of axes whose position is given in millimetres."""
    W, H = fig.get_size_inches() / MM
    ax = fig.add_axes([x / W, y / H, w / W, h / H])
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color(LINE)
    ax.tick_params(length=2, width=0.6, color=LINE, labelcolor=INK2, labelsize=7.5, pad=2)
    ax.grid(axis="y", color=GRID, lw=0.6)
    ax.set_axisbelow(True)
    return ax


def titled(ax, title, unit=None):
    ax.set_title(title, loc="left", fontsize=8.5, color=INK, weight="bold", pad=4)
    if unit:
        ax.set_title(unit, loc="right", fontsize=7.5, color=INK2, pad=4)


def save(fig, name, png=None):
    fig.savefig(OUT / f"{name}.pdf", metadata={"CreationDate": None, "Creator": None, "Producer": None})
    if png:
        fig.savefig(Path(png) / f"{name}.png", dpi=170)
    plt.close(fig)
