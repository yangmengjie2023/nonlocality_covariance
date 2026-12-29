"""Plot selected data from Figure 1."""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "fig1_data"
COLORS = {0.5: "#4C72B0", 1.0: "#55A868", 2.0: "#C44E52",
          3.0: "#8172B2", 4.0: "#CCB974", 5.0: "#64B5CD"}

spectra = pd.read_csv(DATA / "bloch_spectra.csv")
for panel, data in spectra.groupby("panel"):
    fig, ax = plt.subplots(figsize=(4, 3))
    for alpha, group in data[data.model == "LR"].groupby("alpha"):
        ax.plot(group.Re_E, group.Im_E, color=COLORS[alpha],
                label=rf"$\alpha={alpha:g}$")
    nn = data[data.model == "NN"]
    ax.plot(nn.Re_E, nn.Im_E, "--", color="black", label="NN")
    ax.set(xlabel=r"$\mathrm{Re}\,E$", ylabel=r"$\mathrm{Im}\,E$",
           title=rf"$N={int(data.N.iloc[0])}$")
    ax.legend(fontsize=8, frameon=False, ncol=2)
    fig.tight_layout()
    fig.savefig(ROOT / f"fig1{panel}.pdf")
    plt.close(fig)

gaps = pd.read_csv(DATA / "obc_band_edge_gaps.csv")
fit = pd.read_csv(DATA / "alpha3_log_corrected_fit.csv")
fig, ax = plt.subplots(figsize=(4, 3))
for alpha, group in gaps[gaps.model == "LR"].groupby("alpha"):
    ax.loglog(group.N, group.E1_minus_E2, "o" if alpha == 3 else "o-",
              ms=3, color=COLORS[alpha], label=rf"$\alpha={alpha:g}$")
ax.loglog(fit.N, fit.fitted_gap, "-", color=COLORS[3])
nn = gaps[gaps.model == "NN"]
ax.loglog(nn.N, nn.E1_minus_E2, "s--", ms=3, color="black", label="NN")
ax.set(xlabel=r"$N$", ylabel=r"$E_1-E_2$")
ax.legend(fontsize=8, frameon=False, ncol=2)
fig.tight_layout()
fig.savefig(ROOT / "fig1c.pdf")
plt.close(fig)
