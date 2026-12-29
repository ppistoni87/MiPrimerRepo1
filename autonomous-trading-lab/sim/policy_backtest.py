"""Hipótesis H1-H3 con la política de riesgo aplicada (research/2026-12-29-menor-perdida.md).
Uso: python sim/policy_backtest.py DATOS results/"""
import sys, json, math, tomllib
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).parent))
from validation import *; from backtest import Sim, load, ewvol
from montecarlo import equity, stats
POL = tomllib.load(open(Path(__file__).parents[1] / "config/risk_policy.toml", "rb"))
E_, C_, S_ = POL["exposicion"], POL["cortes"], POL["stop"]; STOP_SLIP, C0 = .02, 1000.0

def ohlc(d, cols, ix, kind="ohlc"):
    H, L = (pd.DataFrame(index=ix, columns=cols, dtype=float) for _ in "HL")
    for c in cols:
        p = Path(d) / f"{kind}_1d_{c}.parquet"
        if p.exists():
            x = pd.read_parquet(p); t = pd.to_datetime(x.ts, unit="ms").dt.floor("D"); x = x.set_index(t); x = x[~x.index.duplicated()].reindex(ix); H[c] = x.high; L[c] = x.low
    return H.values, L.values

class Book:
    """Cartera con mínimos de orden, stops, cortes y muerte. Pesos relativos al capital de ese momento."""
    def __init__(s, R, hi, lo, F, vol, cost, minord, base_ix, policy=True):
        s.R, s.hi, s.lo, s.F, s.vol, s.cost, s.minord, s.ix, s.pol = R, hi, lo, F, vol, cost, minord, base_ix, policy
    def run(s, sig, t0, mult=1.0):
        n = s.R.shape[1]; q = np.zeros(n); eq = peak = C0; stop = np.full(n, np.nan); entry = np.ones(n)
        half = dead = False; hold = None; wk = C0; net, log = [], dict(stops=0, cortes=0, omitidas=0, muerte=None)
        P = np.zeros((len(s.ix), n))
        for t in range(t0 - 1, len(s.ix) - 1):
            e0 = eq; monday = s.ix[t].weekday() == 0
            if monday: wk = eq
            def trade(new):                                   # q en USD
                nonlocal q, eq
                d = new - q; small = np.abs(d) < np.where(new == 0, 0, s.minord[t]); log["omitidas"] += int((small & (np.abs(d) > .01)).sum())
                d = np.where(small, 0, d); eq -= (np.abs(d) * s.cost[t]).sum() * mult; q = q + d; return d != 0
            if not dead and (monday or t == t0 - 1):
                hold = sig(t) * (.5 if half else 1); ch = trade(hold * eq)
                dist = np.clip(S_["vol_diaria_multiplo"] * s.vol[t], S_["distancia_min"], S_["distancia_max"])
                stop = np.where(ch, dist, stop); entry = np.where(ch, 1.0, entry)
            # día siguiente: precio relativo a la entrada, stop con máximo o mínimo
            r = s.R[t + 1].copy(); hit = np.zeros(n, bool)
            if s.pol:
                long_ = q > 0; lvl = np.where(long_, 1 - stop, 1 + stop) / entry - 1
                hit = (q != 0) & np.where(long_, s.lo[t + 1] <= lvl, s.hi[t + 1] >= lvl)
                r = np.where(hit, lvl - np.sign(q) * STOP_SLIP, r)
            pnl = q * (r - s.F[t + 1]); eq += pnl.sum(); P[t + 1] = pnl / e0; q = q * (1 + r); entry = entry * (1 + r)
            if hit.any(): eq -= (np.abs(q[hit]) * s.cost[t][hit]).sum() * mult; q[hit] = 0; log["stops"] += int(hit.sum())
            if s.pol and not dead:
                peak = max(peak, eq); dd = 1 - eq / peak
                if dd >= C_["caida_mata"] or eq <= C_["capital_minimo_usd"]: trade(q * 0); dead = True; log["muerte"] = str(s.ix[t + 1].date())
                elif eq / wk - 1 <= -C_["perdida_semanal"]: trade(q * 0); log["cortes"] += 1
                elif eq / e0 - 1 <= -C_["perdida_diaria"]:     # cierra y reabre a las 00:00: paga dos veces
                    eq -= 2 * (np.abs(q) * s.cost[t]).sum() * mult; log["cortes"] += 1
                half = dd >= C_["caida_reduce"] or (half and eq < peak)
            net.append(eq / e0 - 1)
        return pd.Series(net, s.ix[t0:]), P[t0:], log

def build(d):
    P, Q, F, SP = load(d); P = P.drop(columns=[c for c in ("PAXGUSDT", "XAUTUSDT") if c in P]); k = P.columns; Q, F, SP = Q[k], F[k], SP[k].reindex(P.index)
    M = Sim(P, Q.where(SP.notna()), F, SP)                    # el ranking exige par al contado
    vol = pd.DataFrame(M.R).pow(2).ewm(halflife=30).mean().pow(.5).values
    prev = P.shift(1).values; H, L = ohlc(d, k, P.index); hi, lo = np.nan_to_num(H / prev - 1), np.nan_to_num(L / prev - 1)
    need = [c for i, c in enumerate(k) if (M.rank[M.t0 - 1:, i] < 20).any()]; miss = [c for c in need if not (Path(d) / f"ohlc_1d_{c}.parquet").exists()]
    assert not miss, f"faltan máximos y mínimos: {miss}"
    b = k.get_loc("BTCUSDT"); mo = np.full(P.shape, 5.0); mo[:, b] = 50.0
    h1 = Book(M.R, hi, lo, M.F, vol, np.where(M.rank < 5, 8e-4, 13e-4), mo, P.index)
    def s1(t):
        m = M.mom(t, 28); u = sorted((i for i in np.where(M.rank[t] < 20)[0] if np.isfinite(m[i])), key=lambda i: m[i]); w = np.zeros(len(k))
        if len(u) < 12: return w
        w[u[-6:]] = 1 / 6; w[u[:6]] = -1 / 6; v = ewvol(M.R[t - 89:t + 1] @ w); cap = E_["por_altcoin_short_max"]
        return np.clip(w * E_["vol_objetivo_anual"] / v, -cap, cap)
    B = ["BTCUSDT", "ETHUSDT"]; X = SP[B]; R2 = np.nan_to_num(X.pct_change(fill_method=None).values); xv = pd.DataFrame(R2).pow(2).ewm(halflife=30).mean().pow(.5).values
    j = [k.get_loc(c) for c in B]                              # máximos y mínimos del perpetuo como aproximación del contado
    h2 = Book(R2, hi[:, j], lo[:, j], R2 * 0, xv, np.full(X.shape, 13e-4), np.full(X.shape, 5.0), P.index)
    def s2(t):
        p = X.values; on = np.mean([p[t] / p[t - q] > 1 for q in (28, 90)], 0); v = xv[t] * 365**.5; w = on / v / (1 / v).sum()
        pv = ewvol(R2[t - 89:t + 1] @ w) if on.any() else 1; return np.minimum(w * min(E_["vol_objetivo_anual"] / pv, 1), E_["por_instrumento_max"])
    return M, h1, s1, h2, s2, k, B

if __name__ == "__main__":
    d, out = sys.argv[1], Path(sys.argv[2]); M, h1, s1, h2, s2, k, B = build(d); res, A = {}, {}
    def go(mult=1.0, drop=None):
        f1 = (lambda t: np.where(np.arange(len(k)) == drop, 0, s1(t))) if drop is not None and drop < len(k) else s1
        a, pa, la = h1.run(f1, M.t0, mult); b, pb, lb = h2.run(s2, M.t0, mult); return {"H1": (a, pa, la), "H2": (b, pb, lb), "H3": ((a + b) / 2, None, None)}
    base, dbl = go(), go(2.0); y = len(base["H1"][0]) / 365; n = 32
    sr0 = ((1 - EULER) * N.inv_cdf(1 - 1 / n) + EULER * N.inv_cdf(1 - 1 / (n * math.e))) / math.sqrt(y); res["sharpe_azar_32"] = sr0
    bi = int(np.argmax(base["H1"][1].sum(0))); wo1 = go(drop=bi)["H1"][0]; b2 = int(np.argmax(base["H2"][1].sum(0)))
    wo2 = h2.run(lambda t: np.where(np.arange(2) == b2, 0, s2(t)), M.t0)[0]; wo = {"H1": wo1, "H2": wo2, "H3": (wo1 + wo2) / 2}
    nop = {}
    for b, s, nm in ((h1, s1, "H1"), (h2, s2, "H2")): b.pol = False; nop[nm] = b.run(s, M.t0)[0]; b.pol = True
    nop["H3"] = (nop["H1"] + nop["H2"]) / 2; rows = []
    for h in ("H1", "H2", "H3"):
        x = base[h][0]; A[h] = x; e = (1 + x).cumprod(); yr = x.groupby(x.index.year).sum(); tr = x.drop(x.nlargest(10).index.union(x.nsmallest(10).index))
        g = dict(sharpe=sharpe(x), sharpe_2x=sharpe(dbl[h][0]), psr_vs_azar=psr(x.values, sr0), anios_positivos=f"{(yr > 0).sum()}/{len(yr)}", recorte=sharpe(tr), sin_mejor=sharpe(wo[h]), sin_politica=sharpe(nop[h]),
                 cagr=e.iloc[-1] ** (1 / y) - 1, vol=x.std() * 365**.5, max_dd=(e / e.cummax().clip(lower=1) - 1).min(), peor_dia=x.min(), desde_2025=sharpe(x[x.index >= "2025"]))
        g["pasa_G1"] = bool(g["sharpe_2x"] > 0 and g["psr_vs_azar"] >= .95 and (yr > 0).mean() > .5 and g["recorte"] > 0 and g["sin_mejor"] > 0)
        rows.append(dict(id=h, **g)); print(h, base[h][2], "por año", yr.round(3).to_dict())
    print("mejor activo H1:", k[bi], "H2:", B[b2]); T = pd.DataFrame(rows); T.to_csv(out / "hipotesis.csv", index=False, float_format="%.4f")
    A = pd.DataFrame(A); A.to_csv(out / "hipotesis_retornos.csv", float_format="%.6f"); L = []
    for h in A:
        Z = boot(A[h].values - .5 * max(A[h].mean(), 0), 365, n=10000)
        for c in (0, 5, 20, 100): L.append(dict(id=h, costo=c, **stats(equity(Z, c))))
    L = pd.DataFrame(L); L.to_csv(out / "hipotesis_bootstrap.csv", index=False, float_format="%.4f")
    json.dump(res, open(out / "hipotesis.json", "w")); pd.set_option("display.width", 250, "display.max_columns", 30)
    print("azar", round(sr0, 2)); print(T.round(3).T.to_string()); print(L.round(3).iloc[:, :8].to_string()); print(A.corr().round(2))
