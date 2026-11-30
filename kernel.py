"""Helpers for the Nat Commun 2025 (doi:10.1038/s41467-025-61070-z) figure look."""
import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt

NATURE_YOUNG_DARK = "#2878B5"
NATURE_YOUNG_LIGHT = "#80AFD3"
NATURE_OLD_DARK = "#C82423"
NATURE_OLD_LIGHT = "#DE7D7D"
NATURE_YOUNG_TX_DARK = "#9AC9DB"
NATURE_YOUNG_TX_LIGHT = "#C3DFEA"
NATURE_OLD_TX_DARK = "#F8AC8C"
NATURE_OLD_TX_LIGHT = "#FBCEBB"
NATURE_GREY_DARK = "#7F7F7F"
NATURE_GREY_LIGHT = "#C9C9C9"
NATURE_NS = "#D9D9D9"
NATURE_DIVERGING = ("#2878B5", "#80AFD3", "#C3DFEA", "#F7F7F7",
                    "#F8AC8C", "#DE7D7D", "#C82423")
NATURE_MARKERS = ("o", "s", "^", "v", "D", "P")


def nature_palette():
    """Named dark/light pairs plus volcano and diverging colours."""
    return {
        "young": (NATURE_YOUNG_DARK, NATURE_YOUNG_LIGHT),
        "old": (NATURE_OLD_DARK, NATURE_OLD_LIGHT),
        "young_tx": (NATURE_YOUNG_TX_DARK, NATURE_YOUNG_TX_LIGHT),
        "old_tx": (NATURE_OLD_TX_DARK, NATURE_OLD_TX_LIGHT),
        "grey": (NATURE_GREY_DARK, NATURE_GREY_LIGHT),
        "up": NATURE_OLD_DARK, "down": NATURE_YOUNG_DARK, "ns": NATURE_NS,
        "diverging": list(NATURE_DIVERGING),
    }


def nature_cmap(name="nature_div"):
    return mpl.colors.LinearSegmentedColormap.from_list(name, list(NATURE_DIVERGING))


def apply_nature_style(base=7.0, axis_width=1.0):
    mpl.rcParams.update({
        "font.family": "sans-serif",
        "font.sans-serif": ["Arial", "Helvetica", "Liberation Sans", "DejaVu Sans"],
        "font.size": base, "axes.labelsize": base + 0.5,
        "axes.titlesize": base + 0.5, "xtick.labelsize": base,
        "ytick.labelsize": base, "legend.fontsize": base,
        "axes.linewidth": axis_width, "axes.edgecolor": "black",
        "xtick.major.width": axis_width, "ytick.major.width": axis_width,
        "xtick.major.size": 3.0, "ytick.major.size": 3.0,
        "xtick.direction": "out", "ytick.direction": "out",
        "axes.spines.top": False, "axes.spines.right": False,
        "legend.frameon": False, "lines.linewidth": 1.0,
        "pdf.fonttype": 42, "ps.fonttype": 42, "svg.fonttype": "none",
        "figure.facecolor": "white", "savefig.facecolor": "white",
    })


def nature_pformat(p):
    """Paper style: lowercase, unspaced, four decimals; p<0.0001 floor."""
    return "p<0.0001" if p < 0.0001 else "p=%.4f" % p


def nature_sig(ax, x0, x1, y, p, lw=1.0, pad_pt=1.5, fontsize=None, text=None):
    """Plain horizontal comparison line (no drop ticks) with exact p above."""
    ax.plot([x0, x1], [y, y], color="black", lw=lw, solid_capstyle="butt",
            clip_on=False)
    ax.annotate(text if text is not None else nature_pformat(p),
                ((x0 + x1) / 2.0, y), xytext=(0, pad_pt),
                textcoords="offset points", ha="center", va="bottom",
                fontsize=fontsize, annotation_clip=False)


def nature_colors_for(n, colors=None):
    """Default (dark, light) pairs by group count, following the paper.

    2 groups: young, old.  3: young, old, grey (third group is not in the
    paper).  4 (2 x 2 factorial, paper order): young, young+tx, old, old+tx.
    """
    if colors is not None:
        return colors
    pal = nature_palette()
    keys = {2: ["young", "old"], 3: ["young", "old", "grey"],
            4: ["young", "young_tx", "old", "old_tx"]}.get(n)
    if keys is None:
        keys = (["young", "old", "young_tx", "old_tx", "grey"] * 4)[:n]
    return [pal[k] for k in keys]


def nature_bar(ax, data, order, colors=None, markers=None, width=0.62,
               jitter=0.12, point_size=22, seed=0):
    """Mean bar (light fill) + SD error bar + outlined replicate points."""
    rng = np.random.default_rng(seed)
    cols = nature_colors_for(len(order), colors)
    mk = markers if markers is not None else NATURE_MARKERS
    for i, g in enumerate(order):
        v = np.asarray(data[g], dtype=float)
        v = v[~np.isnan(v)]
        dark, light = cols[i]
        m, sd = v.mean(), v.std(ddof=1) if len(v) > 1 else 0.0
        ax.bar(i, m, width=width, color=light, edgecolor="none", zorder=1)
        ax.errorbar(i, m, yerr=sd, fmt="none", ecolor="black", elinewidth=1.0,
                    capsize=3.5, capthick=1.0, zorder=2)
        ax.scatter(i + rng.uniform(-jitter, jitter, len(v)), v, s=point_size,
                   marker=mk[i % len(mk)], color=dark, edgecolors="black",
                   linewidths=0.6, zorder=3)
    ax.set_xticks(range(len(order)))
    ax.set_xticklabels(order)
    ax.set_xlim(-0.6, len(order) - 0.4)
    ax.set_ylim(bottom=0)


def nature_box(ax, data, order, colors=None, markers=None, width=0.55,
               jitter=0.14, point_size=12, seed=0):
    """Box plot in the same colour logic: light box, black lines, dark points."""
    rng = np.random.default_rng(seed)
    cols = nature_colors_for(len(order), colors)
    mk = markers if markers is not None else NATURE_MARKERS
    vals = [np.asarray(data[g], dtype=float) for g in order]
    bp = ax.boxplot(vals, positions=range(len(order)), widths=width,
                    showfliers=False, patch_artist=True,
                    boxprops=dict(edgecolor="black", linewidth=0.7),
                    whiskerprops=dict(color="black", linewidth=0.7),
                    capprops=dict(color="black", linewidth=0.7),
                    medianprops=dict(color="black", linewidth=1.2))
    for patch, (dark, light) in zip(bp["boxes"], cols):
        patch.set_facecolor(light)
    for i, v in enumerate(vals):
        ax.scatter(i + rng.uniform(-jitter, jitter, len(v)), v, s=point_size,
                   marker=mk[i % len(mk)], color=cols[i][0],
                   edgecolors="black", linewidths=0.4, zorder=3)
    ax.set_xticks(range(len(order)))
    ax.set_xticklabels(order)


def nature_group_table(ax, rows, row_height=0.09, gap=0.02, fontsize=None):
    """Boxed factorial label table under the x-axis.

    rows: top-to-bottom list of label lists; each row's cells split the
    x-range evenly, e.g. [["Young", "Old"], ["veh", "ALA", "veh", "ALA"]].
    """
    from matplotlib.patches import Rectangle
    x0, x1 = ax.get_xlim()
    trans = ax.get_xaxis_transform()
    ax.set_xticklabels([])
    y = -gap
    for row in rows:
        n = len(row)
        w = (x1 - x0) / n
        for j, lab in enumerate(row):
            ax.add_patch(Rectangle((x0 + j * w, y - row_height), w, row_height,
                                   transform=trans, fill=False, lw=0.8,
                                   edgecolor="black", clip_on=False))
            ax.text(x0 + (j + 0.5) * w, y - row_height / 2, lab,
                    transform=trans, ha="center", va="center",
                    fontsize=fontsize, clip_on=False)
        y -= row_height
