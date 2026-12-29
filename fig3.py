"""Plot the theoretical boundary curves in Figure 3."""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parent
data = pd.read_csv(ROOT / "fig3_data" / "theory_boundary_vertices.csv")
colors = {
    ("I-II", 1): "#075985", ("I-II", 2): "#741F2C",
    ("I-III", 1): "#006B5B", ("I-III", 2): "#5B2C83",
    ("II-III", 1): "#9A3412",
}
fig, ax = plt.subplots(figsize=(5, 3.6))
for (family, component), group in data.groupby(["family", "component"]):
    group = group.sort_values("vertex_index")
    ax.semilogx(group.D, group.alpha, color=colors[(family, component)],
                label=rf"$\mathcal{{B}}_{{\rm {family}}}^{{({component})}}$")
ax.set(xlabel=r"$D$", ylabel=r"$\alpha$", xlim=(10, 2e5), ylim=(0.5, 3))
ax.legend(frameon=False, fontsize=8)
fig.tight_layout()
fig.savefig(ROOT / "fig3.pdf")
plt.close(fig)
