"""Validación estadística: PSR/DSR (Bailey y López de Prado), PBO por CSCV y bootstrap estacionario."""
import itertools, math
from statistics import NormalDist
import numpy as np
N = NormalDist(); EULER = .5772156649

def sharpe(r, ann=365):
    s = np.std(r, ddof=1); return float(np.mean(r) / s * math.sqrt(ann)) if s > 1e-15 else 0.0

def psr(r, sr0_ann=0.0, ann=365):
    """P(Sharpe verdadero > sr0) corrigiendo asimetría y curtosis."""
    r = np.asarray(r); n = len(r); s = sharpe(r, 1); s0 = sr0_ann / math.sqrt(ann)
    z = (r - r.mean()) / r.std(); g3, g4 = (z**3).mean(), (z**4).mean()
    return N.cdf((s - s0) * math.sqrt(n - 1) / math.sqrt(1 - g3 * s + (g4 - 1) / 4 * s * s))

def dsr(r, trial_sharpes_ann, ann=365):
    """PSR contra el máximo Sharpe esperado por azar entre N ensayos."""
    t = np.asarray(trial_sharpes_ann); n = len(t)
    sr0 = np.std(t, ddof=1) * ((1 - EULER) * N.inv_cdf(1 - 1 / n) + EULER * N.inv_cdf(1 - 1 / (n * math.e)))
    return psr(r, sr0, ann)

def pbo(M, S=10):
    """M: días x configuraciones. Fracción de particiones en que la mejor in-sample queda bajo la mediana fuera de muestra."""
    B = np.array_split(np.arange(len(M)), S); bad = []
    sh = lambda X: X.mean(0) / X.std(0)
    for c in itertools.combinations(range(S), S // 2):
        i = np.concatenate([B[k] for k in c]); o = np.concatenate([B[k] for k in range(S) if k not in c])
        best = np.argmax(sh(M[i])); so = sh(M[o]); bad.append((so < so[best]).sum() / (len(so) - 1) < .5)
    return float(np.mean(bad))

def boot(r, horizon, n=10000, block=20, seed=7):
    """Bootstrap estacionario (Politis y Romano): conserva autocorrelación y colas reales."""
    g = np.random.default_rng(seed); T = len(r); idx = np.empty((n, horizon), int); idx[:, 0] = g.integers(0, T, n)
    for t in range(1, horizon):
        idx[:, t] = np.where(g.random(n) < 1 / block, g.integers(0, T, n), (idx[:, t - 1] + 1) % T)
    return np.asarray(r)[idx]
