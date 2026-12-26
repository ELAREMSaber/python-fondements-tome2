import numpy as np
import pandas as pd

# Lecture des données nettoyées
df = pd.read_csv("mesures_ressort_nettoyees.csv")

# Extraction des vecteurs numériques
x = df["allongement_m"].to_numpy()  # allongement (m)
y = df["force_N"].to_numpy()        # force (N)

if len(x) < 2 or not (np.isfinite(x).all() and np.isfinite(y).all()):
    raise ValueError(
        "Au moins deux couples de valeurs finies sont nécessaires."
    )
if np.ptp(x) == 0.0:
    raise ValueError("Les abscisses doivent prendre au moins deux valeurs.")

# Ajustement de y = a * x + b par moindres carrés
 
coefficients, _, rang, _, _ = np.polyfit(x, y, deg=1, full=True)
if rang != 2:
    raise ValueError(
        "Le rang numérique ne permet pas d'identifier les deux paramètres."
    )
a, b = coefficients

print(f"Pente a (raideur estimée)     = {a:.2f} N/m")
print(f"Ordonnée à l'origine b        = {b:.2e} N")

# Valeurs estimées par le modèle linéaire
y_modele = a * x + b
df["force_modele_N"] = y_modele

print(df[["allongement_m", "force_N", "force_modele_N"]].head())
