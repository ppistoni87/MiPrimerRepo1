"""Probabilidad de alcanzar metas semanales. Uso: python sim/target.py results/"""
import sys; from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).parent)); from validation import boot
o = Path(sys.argv[1]); x = pd.read_csv(o / "hipotesis_retornos.csv", index_col=0)["H2"].values; v = x.std() * 365**.5; rows = []
Z = boot(x, 364, n=20000, seed=11); Z0 = boot(x - x.mean(), 364, n=20000, block=1, seed=12)  # sin rachas: juego justo, debe respetar la cota 1/múltiplo
for nm, R in (("ventaja histórica completa", Z), ("sin ventaja", Z0)):
    for tv in (.4, .8, 1.5, 2.5, 4.0):
        E = np.cumprod(np.maximum(1 + R * tv / v, 0), 1)
        for w in (4, 12, 26, 52):
            top = E[:, :7 * w].max(1)     # generoso: alcanza con tocar la meta en algún momento y retirarse
            for g in (.1, .2, 1.0): rows.append(dict(caso=nm, vol=tv, semanas=w, meta_semanal=g, multiplo=(1 + g) ** w, p_toca=(top >= (1 + g) ** w).mean(), cota_sin_ventaja=(1 + g) ** -w, p_pierde_80=(E[:, :7 * w].min(1) < .2).mean()))
T = pd.DataFrame(rows); f = T[T.caso == "sin ventaja"]; assert (f.p_toca <= f.cota_sin_ventaja + 4 * np.sqrt(f.cota_sin_ventaja / 20000)).all()
T.to_csv(o / "meta_semanal.csv", index=False, float_format="%.6g")
b = T.loc[T.groupby(["caso", "meta_semanal", "semanas"]).p_toca.idxmax()]; pd.set_option("display.width", 200); print(b.round(4).to_string(index=False))
