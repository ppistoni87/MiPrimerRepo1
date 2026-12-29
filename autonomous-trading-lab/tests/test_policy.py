import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[1] / "sim"))
import numpy as np, pandas as pd
from policy_backtest import Book, STOP_SLIP
def book(r, hi=None, lo=None, minord=5.0, cost=0.0):
    r = np.array(r, float).reshape(-1, 1); f = lambda x: r if x is None else np.array(x, float).reshape(-1, 1); o = np.ones_like(r)
    return Book(r, f(hi), f(lo), r * 0, o * .02, o * cost, o * minord, pd.date_range("2024-01-01", periods=len(r)))  # lunes; stop = max(8%, 4 x 2%) = 8%
W = lambda w: lambda t: np.array([w])
def test_stop_corto_limita_la_perdida():
    n, _, l = book([0, .73, 0, 0], hi=[0, .73, 0, 0]).run(W(-.05), 1)
    assert l["stops"] == 1 and np.isclose(n.iloc[0], -.05 * (.08 + STOP_SLIP)) and np.isclose(n.iloc[1:], 0).all()
def test_stop_usa_el_minimo_del_dia_y_no_el_cierre():
    n, _, l = book([0, .01, 0], lo=[0, -.09, 0]).run(W(.3), 1); assert l["stops"] == 1 and np.isclose(n.iloc[0], .3 * -.10)
def test_stop_se_mide_desde_la_entrada():
    n, _, l = book([0, -.05, -.05, 0]).run(W(.3), 1); assert l["stops"] == 1 and np.isclose(n.iloc[0], -.015)
    nivel = .92 / .95 - 1; assert np.isclose(n.iloc[1], .3 * .95 / .985 * (nivel - STOP_SLIP))
def test_sin_stop_no_dispara():
    n, _, l = book([0, .02, .02, -.03]).run(W(.3), 1); assert l["stops"] == 0 and np.isclose((1 + n).prod() - 1, .3 * (1.02 * 1.02 * .97 - 1))
def test_minimo_de_orden_y_costo():
    n, _, l = book([0, .05, 0], minord=50).run(W(.04), 1); assert l["omitidas"] == 1 and (n == 0).all()
    n, _, _ = book([0, 0, 0], cost=.001).run(W(.3), 1); assert np.isclose(n.iloc[0], -.0003)
def test_muerte_es_definitiva():
    r = [0] + [-.0799] * 1 + [0] * 6; r = np.tile(r, 12); n, _, l = book(r).run(W(1.0), 1); assert l["muerte"] and (n[n.index > l["muerte"]] == 0).all()
