---
name: nature-figure
description: "Figure style of Nature Communications 2025 'Lipoic acid functions in Paneth cells to prevent human intestinal stem cell aging' (doi:10.1038/s41467-025-61070-z): young-blue / old-red palette (#2878B5 #80AFD3 #C82423 #DE7D7D, accents #9AC9DB #C3DFEA #F8AC8C), Prism-like bar + SD + outlined points, plain-line significance bars with exact lowercase p, Arial, left/bottom spines only. Load when the user asks for 'nature_figure', 'Nature Communications style', this paper's colours, or a young-vs-old / group-comparison figure in that look. Pairs with sci-figure-requirement (size, dpi, PDF/TIFF rules)."
---

# nature-figure — Nat Commun 2025 (lipoic acid / ISC ageing) figure style

Source: Nat Commun 2025, doi:10.1038/s41467-025-61070-z (open access, CC BY).
Colours below were read pixel-by-pixel from the published Fig. 1 PNG (mode
of each colour cluster), not estimated by eye.

`kernel.py` auto-loads: `apply_nature_style()`, `nature_palette()`,
`nature_cmap()`, `nature_pformat()`, `nature_sig()`, `nature_bar()`,
`nature_box()`, `nature_group_table()`.

This skill sets the **look**. Size, dpi, file-format and the 6-14 pt font
range still come from `sci-figure-requirement`; load both for deliverables.

## 1. Palette

| Role | Dark (points, lines, edges) | Light (bar / box fill) |
|---|---|---|
| Group 1 — young / reference | `#2878B5` | `#80AFD3` |
| Group 2 — old / case | `#C82423` | `#DE7D7D` |
| Group 1 + treatment | `#9AC9DB` | `#C3DFEA` |
| Group 2 + treatment | `#F8AC8C` | `#FBCEBB` |
| Third group not in the paper (e.g. control) | `#7F7F7F` | `#C9C9C9` |

- The paper is two-group (Young vs Old) and maps **young = blue, old = red**.
  Keep that mapping whenever the axis is age.
- Up / down regulation: `#C82423` / `#2878B5`; not significant `#D9D9D9`.
- Diverging map (log fold change, z-score): `#2878B5 → #80AFD3 → #C3DFEA →
  #F7F7F7 → #F8AC8C → #DE7D7D → #C82423` — `nature_cmap()`.
- Treatment arms are the same hue, lighter fill; never introduce a new hue
  for a treated version of an existing group.

## 2. Chart grammar (what the paper's panels do)

- **Bars = mean, error bars = SD**, black, with caps; bar fill = light colour,
  no bar edge. Every replicate drawn on top: dark fill, **black outline**.
- **Marker shape also encodes group** (circle, square, triangle-up,
  triangle-down), so the panel survives greyscale printing.
- **Significance**: a plain horizontal black line (no drop ticks) over the
  compared bars, exact p above it, lowercase and unspaced: `p=0.0087`,
  `p<0.0001`. Four decimals. Non-significant comparisons are shown too when
  they are part of the design (e.g. `p=0.9722`).
- **Factorial designs**: a boxed label table under the x-axis
  (row 1 Young | Old, row 2 veh | ALA | veh | ALA) instead of long tick labels.
- Axes: left and bottom spines only, black, ~1 pt; outward ticks; y-axis
  starts at 0 for bar charts.
- Gene names italic (`$\it{LIAS}$`); units in parentheses in the axis title.
- Panel letters lowercase bold, top-left, outside the axes.
- Legends minimal, placed above the data (marker + group name).

## 3. Workflow

```python
apply_nature_style()                       # rcParams (Arial, spines, sizes)
pal = nature_palette()                     # dict of the colours above
fig, ax = plt.subplots(figsize=sci_figure_size(12, 0.8))   # from sci-figure-requirement
nature_bar(ax, {"Young": y, "Old": o}, order=["Young", "Old"])
nature_sig(ax, 0, 1, y=max_y * 1.08, p=0.0087)
check_sci_figure(fig); save_sci_figure(fig, "fig2a", kind="color")
```

- `nature_bar(ax, data, order, colors=None, markers=None)` — bars, SD, points.
  Default colours by group count: 2 → young, old; 3 → young, old, grey;
  4 (2 × 2 factorial, paper order) → young, young+tx, old, old+tx.
  Pass `colors=[(dark, light), ...]` to override.
- `nature_box(ax, data, order, ...)` — same colour logic for box plots
  (light box, black median/whiskers, dark outlined points).
- `nature_sig(ax, x0, x1, y, p, lw=1.0)` — plain-line comparison bar.
- `nature_group_table(ax, rows)` — rows like
  `[["Young", "Old"], ["veh", "ALA", "veh", "ALA"]]`, drawn under the axis.

## 4. Decisions to flag rather than make silently

- Three or more groups: the paper has no third hue — say which group got grey.
- Switching an existing figure to this palette can **invert colour meaning**
  (e.g. a project that used red for young). State the inversion explicitly.
- `p=0.0087` style replaces "P = 0.009" or asterisks; changing the format of
  an already-reviewed figure is the user's call.
