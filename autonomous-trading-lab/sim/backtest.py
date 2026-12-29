"""Backtest preregistrado (docs/preregistro.md). Uso: python sim/backtest.py DATOS results/"""
import sys, json, math
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).parent))
from validation import sharpe, dsr, pbo, boot
START, SPLIT = "2020-07-01", "2025-01-01"
EXCL = {"USDCUSDT", "BUSDUSDT", "TUSDUSDT", "FDUSDUSDT", "USDPUSDT", "BTCDOMUSDT", "DEFIUSDT", "FOOTBALLUSDT", "BLUEBIRDUSDT", "ALLUSDT"}
TV, CAP, HL = .20, 2.0, 30

def load(d):
    d = Path(d)
    def panel(kind, col):
        out = {}
        for p in d.glob(f"{kind}_*_*.parquet"):
            _, itv, s = p.stem.split("_", 2)
            if itv == "1h" or s in EXCL or s.endswith("SETTLED"): continue
            x = pd.read_parquet(p); t = pd.to_datetime(x.ts, unit="ms")
            if kind == "fund":  # el pago de las 00:00 de t+1 corresponde a la posición tenida durante t
                out[s] = x.rate.groupby((t - pd.Timedelta("1min")).dt.floor("D")).sum()
            else: out[s] = x[col].set_axis(t.dt.floor("D")).groupby(level=0).last()
        return pd.DataFrame(out).sort_index()
    P = panel("perp", "close"); ix = pd.date_range(P.index[0], P.index[-1]); P = P.reindex(ix)
    k = dict(index=ix, columns=P.columns)
    return P, panel("perp", "qv").reindex(**k), panel("fund", "rate").reindex(**k).fillna(0), panel("spot", "close").reindex(**k)

def ewvol(x):
    w = .5 ** (np.arange(len(x))[::-1] / HL); return math.sqrt((w[:, None] * x.reshape(len(x), -1) ** 2).sum() / w.sum() * 365)

class Sim:
    def __init__(s, P, Q, F, S):
        s.ix = P.index; s.cols = P.columns; s.P = np.array(P); s.F = np.array(F)
        s.R = np.array(np.nan_to_num(P.pct_change(fill_method=None))); s.SR = np.nan_to_num(S.pct_change(fill_method=None).values)
        s.has_spot = S.notna().values; s.valid = P.notna().values
        med = Q.rolling(30, min_periods=30).median().values; age = P.notna().cumsum().values
        s.rank = np.full(P.shape, 9999); cur = np.full(P.shape[1], 9999)
        for t in range(len(s.ix)):
            if s.ix[t].weekday() == 0:
                m = np.where((age[t] >= 60) & s.valid[t], np.nan_to_num(med[t]), -1); o = np.argsort(-m, kind="stable")
                cur = np.full(len(m), 9999); k = (m > 0).sum(); cur[o[:k]] = np.arange(k)
            s.rank[t] = np.where(s.valid[t], cur, 9999)
        s.t0 = s.ix.get_loc(pd.Timestamp(START))

    def scale(s, t, w):
        v = ewvol(s.R[t - 89:t + 1] @ w); g = np.abs(w).sum()
        return w * min(TV / v if v > 0 else 0, CAP / g) if g > 0 else w

    def mom(s, t, k): return s.P[t] / s.P[t - k] - 1

    def s1(s, t, looks=(7, 28, 90), n=10):
        u = np.where(s.rank[t] < n)[0]; w = np.zeros(s.P.shape[1])
        for i in u:
            v = ewvol(s.R[t - 59:t + 1, i])
            if v > 0: w[i] = np.mean([np.sign(np.nan_to_num(s.P[t, i] / s.P[t - k, i] - 1)) for k in looks]) / v
        return s.scale(t, w)

    def ls(s, t, look, k, sgn):
        w = np.zeros(s.P.shape[1]); m = s.mom(t, look); u = [i for i in np.where(s.rank[t] < 30)[0] if np.isfinite(m[i])]
        if len(u) < 2 * k: return w
        u = sorted(u, key=lambda i: m[i]); w[u[-k:]] = sgn / k; w[u[:k]] = -sgn / k
        return s.scale(t, w)
    def s2(s, t): return s.ls(t, 28, 6, 1)
    def s4(s, t): return s.ls(t, 1, 6, -1)
    def b0(s, t):
        w = np.zeros(s.P.shape[1]); w[s.cols.get_loc("BTCUSDT")] = 1; return s.scale(t, w)

    def run(s, sig, daily=False, mult=1.0):
        w = np.zeros(s.P.shape[1]); net, gross, turn = [], [], []
        for t in range(s.t0 - 1, len(s.ix) - 1):
            c = 0.0; to = 0.0
            if daily or s.ix[t].weekday() == 0 or t == s.t0 - 1:
                nw = np.where(s.valid[t], sig(t), 0); d = np.abs(nw - w); to = d.sum()
                c = (d * np.where(s.rank[t] < 5, 8e-4, 13e-4)).sum() * mult; w = nw
            g = w @ (s.R[t + 1] - s.F[t + 1]); gross.append(g); net.append(g - c); turn.append(to)
            w = w * (1 + s.R[t + 1]) / (1 + g)
        i = s.ix[s.t0:]; return pd.Series(net, i), pd.Series(gross, i), pd.Series(turn, i)

    def carry(s, mult=1.0):
        """Cada pata usa 0,75x del capital: el resto queda como margen del perpetuo."""
        w = np.zeros(s.P.shape[1]); net, gross, turn = [], [], []
        for t in range(s.t0 - 1, len(s.ix) - 1):
            c = to = 0.0
            if s.ix[t].weekday() == 0 or t == s.t0 - 1:
                f = s.F[t - 6:t + 1].mean(0) * 365; u = (s.rank[t] < 10) & s.has_spot[t] & (f > .10)
                nw = np.where(u, .75 / max(u.sum(), 1), 0); d = np.abs(nw - w); to = 2 * d.sum()
                slip = np.where(s.rank[t] < 5, 3e-4, 8e-4); c = (d * (15e-4 + 2 * slip)).sum() * mult; w = nw
            sr = np.where(s.has_spot[t + 1], s.SR[t + 1], s.R[t + 1])
            g = w @ (sr - s.R[t + 1] + s.F[t + 1]); gross.append(g); net.append(g - c); turn.append(to)
        i = s.ix[s.t0:]; return pd.Series(net, i), pd.Series(gross, i), pd.Series(turn, i)

def s5(d, mult=1.0):
    n = 0; g = 0; to = 0
    for a in ("BTCUSDT", "ETHUSDT", "SOLUSDT"):
        x = pd.read_parquet(f"{d}/perp_1h_{a}.parquet"); p = x.close.set_axis(pd.to_datetime(x.ts, unit="ms")); p = p[~p.index.duplicated()]
        r = p.pct_change(fill_method=None).fillna(0); f = pd.read_parquet(f"{d}/fund_8h_{a}.parquet")
        f = f.rate.groupby((pd.to_datetime(f.ts, unit="ms") - pd.Timedelta("1min")).dt.floor("h")).sum().reindex(p.index).fillna(0)
        v = (r**2).ewm(halflife=HL * 24).mean().pow(.5) * math.sqrt(8760); v = v.where(v.index.hour == 23).ffill()
        w = (np.sign(p / p.shift(24) - 1) * (TV / v).clip(upper=CAP) / 3).fillna(0).loc[p.index >= pd.Timestamp(START) - pd.Timedelta("1h")]
        h = w.shift(1).fillna(0); dg = h * (r - f).reindex(h.index); dt = h.diff().abs().fillna(0)
        day = lambda z: z.groupby(z.index.floor("D")).sum()[START:]
        g = day(dg).add(g, fill_value=0) if not isinstance(g, int) else day(dg); to = day(dt).add(to, fill_value=0) if not isinstance(to, int) else day(dt)
    return g - to * 8e-4 * mult, g, to

def met(n, g, t):
    e = (1 + n).cumprod(); y = len(n) / 365; wk = (1 + n).resample("W").prod() - 1
    return dict(cagr=e.iloc[-1] ** (1 / y) - 1, vol=n.std() * 365**.5, sharpe=sharpe(n), sharpe_bruto=sharpe(g), max_dd=(e / e.cummax().clip(lower=1) - 1).min(),
                rotacion_anual=t.mean() * 365, costo_anual=(g - n).mean() * 365, mejor_semana=wk.max(), peor_semana=wk.min(), semanas_20=float((wk >= .2).mean()))

if __name__ == "__main__":
    d, out = sys.argv[1], Path(sys.argv[2]); S = Sim(*load(d))
    print("símbolos", S.P.shape[1], "hasta", S.ix[-1].date(), "deslistados", int((~S.valid[-1]).sum()))
    F = {"S1 tendencia": lambda m: S.run(S.s1, mult=m), "S2 momentum transversal": lambda m: S.run(S.s2, mult=m), "S3 carry funding": S.carry,
         "S4 reversión 1d": lambda m: S.run(S.s4, True, m), "S5 tendencia intradía": lambda m: s5(d, m), "B0 BTC vol-target": lambda m: S.run(S.b0, mult=m)}
    R = {k: {m: f(m) for m in (.5, 1, 2)} for k, f in F.items()}
    cut = pd.Timestamp(SPLIT); ex = lambda x: x[x.index < cut]; ho = lambda x: x[x.index >= cut]
    tr = [sharpe(ex(R[k][1][0])) for k in F if k[0] == "S"]; rows = []
    for k in F:
        for nm, sl in (("exploracion", ex), ("holdout", ho)):
            r = dict(estrategia=k, tramo=nm, **met(*map(sl, R[k][1])))
            r["sharpe_costo_0.5x"], r["sharpe_costo_2x"] = (sharpe(sl(R[k][m][0])) for m in (.5, 2))
            if nm == "exploracion": r["dsr"] = dsr(ex(R[k][1][0]).values, tr)
            rows.append(r)
    T = pd.DataFrame(rows); T.to_csv(out / "backtest.csv", index=False, float_format="%.4f")
    A = pd.DataFrame({k: R[k][1][0] for k in F}); A.to_csv(out / "retornos_diarios.csv", float_format="%.6f")
    Y = A.groupby(A.index.year).agg(lambda x: sharpe(x)); Y.to_csv(out / "sharpe_por_anio.csv", float_format="%.2f")
    pd.set_option("display.width", 250, "display.max_columns", 30); print(T.round(3).T.to_string()); print(Y.round(2)); print(A.corr().round(2).to_string())
