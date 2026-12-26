import numpy as np
import pandas as pd

df = pd.read_csv("mesures_ressort_nettoyees.csv")
x = df["allongement_m"].to_numpy()
y = df["force_N"].to_numpy()

if len(x) < 2 or not (np.isfinite(x).all() and np.isfinite(y).all()):
    raise ValueError(
        "Au moins deux couples de valeurs finies sont nécessaires."
    )
if np.ptp(x) == 0.0:
    raise ValueError("Les abscisses doivent prendre au moins deux valeurs.")

# Matrice du modèle affine : abscisses et colonne de 1.
matrice = np.column_stack([x, np.ones_like(x)])

# Résolution du problème min ||X theta - y||_2^2
theta, sommes_carres, rang, valeurs_singulieres = np.linalg.lstsq(
    matrice, y, rcond=None
)
if rang != 2:
    raise ValueError(
        "Le rang numérique ne permet pas d'identifier les deux paramètres."
    )
a, b = theta

print(f"Pente a (raideur estimée) = {a:.2f} N/m")
print(f"Ordonnée b                = {b:.2e} N")
