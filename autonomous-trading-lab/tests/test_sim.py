import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[1] / "sim"))
import numpy as np, pandas as pd
from validation import *; from montecarlo import paths, equity, stats; from backtest import Sim

def test_ruido_no_pasa_dsr():
    g = np.random.default_rng(1); M = g.normal(0, .01, (1500, 50)); s = [sharpe(M[:, i]) for i in range(50)]
    assert max(s) > .8 and dsr(M[:, int(np.argmax(s))], s) < .95      # el "ganador" es azar
    assert .25 < pbo(M) < .85
def test_ventaja_real_pasa():
    g = np.random.default_rng(1); M = g.normal(0, .01, (1500, 50)); M[:, 3] += .002
    s = [sharpe(M[:, i]) for i in range(50)]; assert dsr(M[:, 3], s) > .95 and pbo(M) < .05
def test_mc_calibrado():
    r = paths(1, .4, n=4000); assert abs(r.mean() / r.std() * 365**.5 - 1) < .1 and abs(r.std() * 365**.5 - .4) < .04
def test_mc_costo_fijo_exacto():
    E = equity(np.zeros((1, 365)), 100); assert E[0, 60] == 800 and E[0, -1] == 0 and stats(E)["p_ruina"] == 1
def _sim(seed=0, T=400, n=12, ret=None):
    g = np.random.default_rng(seed); ix = pd.date_range("2020-01-01", periods=T); c = ["BTCUSDT"] + [f"A{i}" for i in range(n - 1)]
    r = g.normal(0, .03, (T, n)) if ret is None else ret; P = pd.DataFrame(100 * np.cumprod(1 + r, 0), ix, c)
    return Sim(P, P * 0 + 1e6 * np.arange(n, 0, -1), P * 0, P)
def test_sin_mirar_el_futuro():
    """Cambiar los precios posteriores a t no puede alterar pesos ni retornos hasta t."""
    a, b = _sim(), _sim(); cut = 300; b.P[cut:] *= 3; b.R[cut:] = .5
    assert np.allclose(a.s1(cut - 1), b.s1(cut - 1))
    k = cut - a.t0; assert np.allclose(a.run(a.s1)[0].values[:k], b.run(b.s1)[0].values[:k])
def test_funding_y_costos():
    s = _sim(ret=np.zeros((400, 12))); s.R[:] = 0; s.F[:, 0] = .001
    w = np.zeros(12); w[0] = 1; n, g, t = s.run(lambda t: w)
    assert np.allclose(g, -.001, atol=1e-5) and np.isclose(n.iloc[0], -.001 - 8e-4)   # long paga funding, entrada 8 bps
    n, g, t = s.carry(); assert np.allclose(g[:5], .75 * .001)              # el carry lo cobra
def test_carry_neutral():
    s = _sim(3); s.F[:] = .001; assert np.allclose(s.carry()[1], .75 * .001)
