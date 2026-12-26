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

print(df[["temps_s", "allongement_m", "vitesse_allongement_m_s"]].head())

# La sélection exclut l'absence initiale sans modifier le tableau.
vitesses_valides = df["vitesse_allongement_m_s"].dropna()
print(f"Nombre de vitesses calculables : {len(vitesses_valides)}")

# Centrage et réduction avec la même convention d'écart type.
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
print(f"Moyenne après centrage : {df['allongement_normalise'].mean():.2e}")
print(f"Écart type après réduction : {df['allongement_normalise'].std(ddof=1):.6f}")
