import sys; from pathlib import Path
import pandas as pd, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, NullFormatter
o = Path(sys.argv[1]); I, M, B, Gd = "#191919", "#666666", "#257de0", "#e6e6e6"
plt.rcParams.update({"font.size": 10, "text.color": I, "axes.labelcolor": M, "xtick.color": M, "ytick.color": M, "axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": "#cccccc", "font.family": "DejaVu Sans"})
A = pd.read_csv(o / "retornos_diarios.csv", index_col=0, parse_dates=True); T = pd.read_csv(o / "backtest.csv").set_index(["estrategia", "tramo"]); cut = pd.Timestamp("2025-01-01")
f, ax = plt.subplots(2, 3, figsize=(11, 5.8), sharex=True, sharey=True)
for a, k in zip(ax.flat, A):
    e = 1000 * (1 + A[k]).cumprod(); a.axvspan(cut, A.index[-1], color="#f3f3f3", lw=0); a.axhline(1000, color="#999999", lw=.8); a.plot(e, color=B, lw=1.6); a.set_yscale("log")
    s = [T.loc[(k, t), "sharpe"] for t in ("exploracion", "holdout")]
    a.set_title(k, loc="left", fontsize=11, color=I); a.text(.02, .04, f"Sharpe neto {s[0]:.2f} | reserva {s[1]:.2f}".replace(".", ","), transform=a.transAxes, color=M, fontsize=9)
    a.set_yticks([100, 300, 1000, 3000]); a.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:,.0f}".replace(",", "."))); a.yaxis.set_minor_formatter(NullFormatter()); a.grid(axis="y", color=Gd, lw=.7); a.set_axisbelow(True)
f.suptitle("USD 1.000 iniciales, neto de costos (escala logarítmica; gris = reserva 2025-2026)", x=.01, ha="left", fontsize=12); f.tight_layout(); f.savefig(o / "estrategias.png", dpi=170); plt.close(f)
m = pd.read_csv(o / "montecarlo.csv"); m = m[(m.vol == .4) & m.sharpe.isin([0, 1, 2])]
f, a = plt.subplots(figsize=(9, 4)); C = [0, 10, 100, 200]; W = .26
for j, (s, c) in enumerate(zip([0, 1, 2], [B, "#f47230", "#00b894"])):
    v = [m[(m.sharpe == s) & (m.costo_mes == x)].p_ganar.iloc[0] * 100 for x in C]; x = np.arange(4) + (j - 1) * W
    a.bar(x, v, W * .92, color=c, label=f"Sharpe {s}"); [a.text(q, y + 1.5, f"{y:.0f}%", ha="center", color=I, fontsize=9) for q, y in zip(x, v)]
a.set_xticks(range(4), [f"USD {x}/mes" for x in C]); a.set_yticks([0, 50, 100], ["0%", "50%", "100%"]); a.set_ylim(0, 108); a.grid(axis="y", color=Gd, lw=.7); a.set_axisbelow(True); a.tick_params(length=0)
a.legend(frameon=False, ncol=3, loc="upper right", bbox_to_anchor=(1, 1.02)); a.set_title("Probabilidad simulada de terminar el año con más de USD 1.000, según costo fijo", loc="left", fontsize=12, color=I, pad=14)
f.tight_layout(); f.savefig(o / "costo_fijo.png", dpi=170)
