"""Monte Carlo de capital, ruina y costos fijos. Uso: python sim/montecarlo.py results/"""
import sys, json, math
from pathlib import Path
import numpy as np, pandas as pd
D = 365; C0 = 1000.0; RUIN = 300.0  # bajo USD 300 los mínimos por orden impiden diversificar

def paths(sharpe, vol, n=20000, days=D, seed=7, df=4):
    """Retornos diarios con colas pesadas (t de Student) y volatilidad persistente.
    La exposición es constante (no persigue la volatilidad); el Sharpe es aritmético y neto de comisiones."""
    r = np.random.default_rng(seed)
    z = r.standard_t(df, (n, days)) / math.sqrt(df / (df - 2))
    h = np.empty((n, days)); x = r.normal(0, .4, n)
    for t in range(days):
        x = .97 * x + r.normal(0, .4 * math.sqrt(1 - .97**2), n); h[:, t] = x
    s = np.exp(h - .4**2)                      # E[s^2] = 1
    return np.maximum(sharpe * vol / D + vol / math.sqrt(D) * s * z, -1.0)

def equity(ret, monthly_cost=0.0, stop=None):
    """El costo se debita cada 30 días. stop: nivel de capital en el que se deja de operar para siempre."""
    n, days = ret.shape; e = np.full(n, C0); E = np.empty((n, days + 1)); E[:, 0] = C0
    live = np.ones(n, bool)
    for t in range(days):
        e = np.where(live, e * (1 + ret[:, t]), e)
        if monthly_cost and (t + 1) % 30 == 0: e = np.where(live, np.maximum(e - monthly_cost, 0), e)
        live &= e > (stop or 0); E[:, t + 1] = e
    return E

def stats(E):
    peak = np.maximum.accumulate(E, 1); dd = 1 - E / peak
    w = E[:, 7::7] / np.maximum(E[:, :-7:7][:, :E[:, 7::7].shape[1]], 1e-9) - 1
    f = E[:, -1]
    return dict(mediana=np.median(f), p5=np.quantile(f, .05), p95=np.quantile(f, .95),
                p_ganar=(f > C0).mean(), p_ruina=(E.min(1) < RUIN).mean(), p_dd50=(dd.max(1) > .5).mean(),
                p_semana20=(w >= .2).any(1).mean(), p_20_sostenido=(f >= C0 * 1.2**52).mean(),
                p_duplicar=(f >= 2 * C0).mean())

def min_track_years(sr, conf=1.6449): return (conf / sr) ** 2

if __name__ == "__main__":
    out = Path(sys.argv[1]); rows = []
    for sr in (-1, 0, .5, 1, 2, 3):
        for vol in (.2, .4, .8, 1.5):
            r = paths(sr, vol)
            for c in (0, 10, 100, 200):
                rows.append(dict(sharpe=sr, vol=vol, costo_mes=c, **stats(equity(r, c))))
    m = pd.DataFrame(rows); m.to_csv(out / "montecarlo.csv", index=False, float_format="%.4f")
    # Costo fijo que hay que ganar solo para empatar
    be = [dict(costo_mes=c, capital=k, mensual=c / k, anual=(1 + c / k) ** 12 - 1)
          for c in (5, 10, 25, 100, 200) for k in (1000, 5000, 10000, 25000)]
    pd.DataFrame(be).to_csv(out / "costo_fijo.csv", index=False, float_format="%.4f")
    g = 52 * math.log(1.2)
    k = dict(multiplo_anual_20_semanal=1.2**52, crecimiento_log=g, sharpe_min_kelly=math.sqrt(2 * g),
             sharpe_min_medio_kelly=math.sqrt(8 * g / 3),
             anios_para_validar={s: min_track_years(s) for s in (.5, 1, 1.5, 2, 3)},
             sharpe_min_detectable_4_semanas=1.6449 / math.sqrt(4 / 52), sharpe_min_detectable_90_dias=1.6449 / math.sqrt(90 / 365))
    json.dump(k, open(out / "claves.json", "w"), indent=1)
    print(json.dumps(k, indent=1)); print(m[m.costo_mes.isin([0, 100])].round(3).to_string())
