import numpy as np
import pandas as pd

df = pd.read_csv("mesures_ressort.csv")

# Des observations finies et des temps distincts sont nécessaires.
valeurs = df[["temps_s", "allongement_m"]].to_numpy(dtype=float)
if not np.isfinite(valeurs).all():
    raise ValueError("Les temps et les allongements doivent être finis.")
df = df.sort_values("temps_s").copy()
intervalles_s = df["temps_s"].diff()
if not np.isfinite(intervalles_s.iloc[1:]).all():
    raise ValueError("Les intervalles doivent être représentables et finis.")
if (intervalles_s.iloc[1:] <= 0).any():
    raise ValueError("Les instants doivent être distincts.")

# Taux moyen sur l'intervalle précédent, exprimé en m/s.
df["vitesse_allongement_m_s"] = (
    df["allongement_m"].diff() / intervalles_s
)
if not np.isfinite(df["vitesse_allongement_m_s"].iloc[1:]).all():
    raise ValueError("Les vitesses calculées doivent être finies.")

# La première vitesse reste inconnue : on ne la remplace pas par zéro.
print(df.head())
