"""Plot the theoretical critical-length curves in Figure 2(d-f)."""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parent
data = pd.read_csv(ROOT / "fig2_data" / "theory_curves.csv")
models = {
    "fully_local": ("NN-NN", "#1B3B6F"),
    "nonlocal_rungs": ("NN-LR", "#E8731F"),
    "fully_nonlocal": ("LR-LR", "#2A9D8F"),
}
for panel, (alpha, group) in zip("def", data.groupby("alpha")):
    fig, ax = plt.subplots(figsize=(4, 3))
    for column, (label, color) in models.items():
        ax.loglog(group.D, group[column], "--", color=color, label=label)
    ax.set(xlabel=r"$D$", ylabel=r"$N_c$", title=rf"$\alpha={alpha:g}$")
    ax.legend(frameon=False)
    fig.tight_layout()
    fig.savefig(ROOT / f"fig2{panel}.pdf")
    plt.close(fig)
