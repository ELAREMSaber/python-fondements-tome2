import numpy as np
import pandas as pd

df = pd.read_csv("mesures_ressort.csv")

x = df["allongement_m"]
if len(x) < 2 or not np.isfinite(x).all():
    raise ValueError("Au moins deux allongements finis sont nécessaires.")
if x.min() == x.max():
    raise ValueError("Une série constante ne peut pas être réduite.")
ecart_type = x.std(ddof=1)
if not np.isfinite(ecart_type) or ecart_type <= 0.0:
    raise ValueError("L'écart type calculé doit être fini et strictement positif.")
df["allongement_normalise"] = (x - x.mean()) / ecart_type

print(df[["allongement_m", "allongement_normalise"]].head())
