"""Descarga velas y funding del bucket público de Binance (solo lectura, sin claves)."""
import sys, io, re, zipfile, urllib.parse
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import pandas as pd
from fetch_lib import get, ls, B
OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)

def frame(keys, cols):
    fs = []
    for k in keys:
        z = zipfile.ZipFile(io.BytesIO(get(f"{B}/{urllib.parse.quote(k)}")))
        d = pd.read_csv(io.BytesIO(z.read(z.namelist()[0])), header=None, low_memory=False)
        d = d[pd.to_numeric(d[0], errors="coerce").notna()]
        fs.append(d[list(cols)].rename(columns=cols).astype(float))
    return pd.concat(fs, ignore_index=True) if fs else pd.DataFrame(columns=cols.values())

def one(a):
    kind, sym, itv = a
    p = OUT / f"{kind}_{itv}_{sym}.parquet"
    if p.exists(): return
    root = {"perp": f"data/futures/um/monthly/klines/{sym}/{itv}/",
            "spot": f"data/spot/monthly/klines/{sym}/{itv}/",
            "fund": f"data/futures/um/monthly/fundingRate/{sym}/"}[kind]
    keys = [k for k in ls(root, "Key") if k.endswith(".zip")]
    cols = {0: "ts", 2: "rate"} if kind == "fund" else {0: "ts", 4: "close", 7: "qv"}
    d = frame(keys, cols)
    if len(d):
        d["ts"] = d.ts.where(d.ts < 1e14, d.ts / 1000)  # spot pasó a microsegundos en 2025
        d.to_parquet(p)

syms = [p.split("/")[-2] for p in ls("data/futures/um/monthly/klines/", "Prefix", "/")]
syms = [s for s in syms if s.endswith("USDT") and s.isascii()]
print(len(syms), "perps USDT")
jobs = [("perp", s, "1d") for s in syms] + [("fund", s, "8h") for s in syms] + [("spot", s, "1d") for s in syms]
jobs += [("perp", s, "1h") for s in ("BTCUSDT", "ETHUSDT", "SOLUSDT")]
def safe(j):
    try: one(j)
    except Exception as e: return (j, repr(e))
with ThreadPoolExecutor(48) as ex: bad = [r for r in ex.map(safe, jobs) if r]
print("fallas", len(bad), bad[:5]); print("archivos", len(list(OUT.glob("*.parquet"))))
