"""Render the published aggregates with Matplotlib 3.10.8."""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

root = Path(__file__).resolve().parent
results = json.loads((root / "results.json").read_text())
plt.rcParams.update({
    "svg.fonttype": "none", "svg.hashsalt": "reference",
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.spines.left": False, "axes.edgecolor": "#b5c4ce",
    "axes.labelcolor": "#233950", "text.color": "#162d45",
    "xtick.color": "#364f63", "ytick.color": "#364f63",
    "font.size": 11, "axes.titleweight": "bold",
})
teal, blue, grey = "#00766d", "#3357ac", "#617585"

fig, axes = plt.subplots(2, figsize=(9, 4.6))
for ax, key, label in zip(axes, ["gentoo_minus_adelie_grams", "goalkeeper_minus_centre_back_years"],
                          ["Gentoo minus Adelie (grams)", "Goalkeeper minus centre-back (years)"]):
    row = results[key]
    low, high = row["percentile_95"]
    centre = row["difference"]
    ax.hlines(0, low, high, color=teal, lw=4)
    ax.scatter([centre], [0], color=blue, s=70, zorder=3)
    if low < 0 < high:
        ax.axvline(0, color=grey, ls="--")
    ax.set_yticks([])
    ax.set_xticks([low, centre, high], [f"{v:,.2f}" for v in (low, centre, high)])
    ax.set_title(label, loc="left", fontsize=11)
    ax.margins(x=.12)

fig.suptitle("Mean differences and 95% bootstrap intervals", fontsize=16, fontweight="bold")
fig.tight_layout(pad=1.5)
fig.savefig(root / "figure.svg", metadata={"Date": None})
