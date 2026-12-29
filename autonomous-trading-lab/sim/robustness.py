"""Diagnósticos POSTERIORES al resultado (no deciden promoción). Uso: python sim/robustness.py DATOS results/"""
import sys, json, math
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).parent))
from validation import *; from backtest import Sim, load; from montecarlo import equity, stats
d, out = sys.argv[1], Path(sys.argv[2]); A = pd.read_csv(out / "retornos_diarios.csv", index_col=0, parse_dates=True)
cut = pd.Timestamp("2025-01-01"); EX, HO = A[A.index < cut], A[A.index >= cut]; res = {}
# 1. DSR con dispersión nula: máximo esperado de 5 ensayos sin ventaja, error estándar 1/sqrt(años)
yrs = len(EX) / 365; e5 = (1 - EULER) * N.inv_cdf(1 - 1 / 5) + EULER * N.inv_cdf(1 - 1 / (5 * math.e))
res["sr_max_esperado_por_azar_5_ensayos"] = e5 / math.sqrt(yrs)
res["dsr_nulo_exploracion"] = {k: psr(EX[k].values, e5 / math.sqrt(yrs)) for k in A}
res["psr_holdout"] = {k: psr(HO[k].values) for k in A}
# 2. Concentración: sin los mejores días
res["sharpe_holdout_sin_mejores"] = {k: {n: sharpe(HO[k].drop(HO[k].nlargest(n).index)) for n in (0, 1, 10)} for k in A}
res["sharpe_total_sin_mejores"] = {k: {n: sharpe(A[k].drop(A[k].nlargest(n).index)) for n in (0, 1, 10)} for k in A}
trim = lambda x, n=10: x.drop(x.nlargest(n).index.union(x.nsmallest(n).index))  # simétrico: quitar solo los mejores sesga hacia abajo
res["sharpe_holdout_recorte_simetrico_10"] = {k: sharpe(trim(HO[k])) for k in A}
# 3. PBO: qué pasa si un agente "optimiza" la tendencia sobre 24 ventanas
D = load(d); S = Sim(*D); X = Sim(*[x.drop(columns="MYXUSDT") for x in D]); m = X.run(X.s2)[0]
res["s2_holdout_sin_MYX"] = sharpe(m[m.index >= cut])
looks = [(a,) for a in (3, 5, 7, 10, 14, 21, 28, 42, 56, 90)] + [(a, b) for a in (3, 7, 14, 21) for b in (28, 56, 90)] + [(7, 28, 90), (5, 21, 60)]
G = pd.DataFrame({str(l): S.run(lambda t, l=l: S.s1(t, l))[0] for l in looks}); ge, gh = G[G.index < cut], G[G.index >= cut]
se = ge.apply(sharpe); b = se.idxmax(); se.rename("sharpe").to_csv(out / "tendencia_24_variantes.csv", float_format="%.4f"); res["pbo_tendencia_24_variantes"] = pbo(ge.values)
res["mejor_variante"] = dict(ventanas=b, sharpe_exploracion=se[b], sharpe_holdout=sharpe(gh[b]), puesto_en_holdout=int(gh.apply(sharpe).rank(ascending=False)[b]), mediana_exploracion=se.median())
# 4. Bootstrap a 1 año del mejor candidato y de una cartera, con recorte del 50% al retorno medio
rows = []
for nm, x in {"S2 completo": A["S2 momentum transversal"], "S2 exploración": EX["S2 momentum transversal"], "S1 completo": A["S1 tendencia"], "B0 BTC": A["B0 BTC vol-target"]}.items():
    for lev in (1, 2, 4):
        for hc in (0, .5):
            y = x.values - hc * max(x.mean(), 0); R = np.maximum(boot(y, 365, n=5000) * lev, -1)
            for c in (0, 32, 100): rows.append(dict(serie=nm, riesgo=lev, recorte=hc, costo_mes=c, **stats(equity(R, c))))
T = pd.DataFrame(rows); T.to_csv(out / "bootstrap.csv", index=False, float_format="%.4f")
json.dump(res, open(out / "robustez.json", "w"), indent=1, ensure_ascii=False); print(json.dumps(res, indent=1, ensure_ascii=False))
print(T[(T.recorte == .5)].round(3).to_string())
