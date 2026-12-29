"""Máximos y mínimos diarios, y contado de los tickers 1000X. Uso: python sim/fetch_ohlc.py DATOS SIMBOLOS.txt"""
import sys; from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
D, L = sys.argv[1:3]
sys.argv = [sys.argv[0], D]
def job(a):
    import io, re, zipfile, urllib.parse, pandas as pd
    from fetch_lib import get, ls, B
    kind, s = a; p = Path(D) / f"{kind}_1d_{s}.parquet"
    if p.exists(): return
    root = f"data/futures/um/monthly/klines/{s}/1d/" if kind == "ohlc" else f"data/spot/monthly/klines/{s.replace('1000000','').replace('1000','')}/1d/"
    fs = []
    for k in [k for k in ls(root, "Key") if k.endswith(".zip")]:
        z = zipfile.ZipFile(io.BytesIO(get(f"{B}/{urllib.parse.quote(k)}"))); d = pd.read_csv(io.BytesIO(z.read(z.namelist()[0])), header=None, low_memory=False)
        d = d[pd.to_numeric(d[0], errors="coerce").notna()]; fs.append(d[[0, 2, 3, 4, 7]].set_axis(["ts", "high", "low", "close", "qv"], axis=1).astype(float))
    if fs: d = pd.concat(fs, ignore_index=True); d["ts"] = d.ts.where(d.ts < 1e14, d.ts / 1000); d.to_parquet(p)
if __name__ == "__main__":
    S = Path(L).read_text().split(); J = [("ohlc", s) for s in S] + [("spot", s) for s in S if s.startswith("1000")]
    with ThreadPoolExecutor(32) as e: list(e.map(job, J))
    print(len(J), "listos")
