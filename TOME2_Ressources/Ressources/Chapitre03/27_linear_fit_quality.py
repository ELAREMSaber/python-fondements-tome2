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

# Ajustement linéaire
coefficients, _, rang, _, _ = np.polyfit(x, y, deg=1, full=True)
if rang != 2:
    raise ValueError(
        "Le rang numérique ne permet pas d'identifier les deux paramètres."
    )
a, b = coefficients

# Valeurs estimées par le modèle
y_modele = a * x + b

# Résidus
residus = y - y_modele

# Erreur quadratique moyenne et racine de l'EQM
eqm = np.mean(residus**2)
reqm = np.sqrt(eqm)

# Coefficient de corrélation linéaire entre x et y
# Les abscisses sont non constantes, d'après le contrôle précédent.
# Une force constante rend aussi la corrélation indéfinie.
corr = np.nan if np.ptp(y) == 0.0 else np.corrcoef(x, y)[0, 1]

print(f"Erreur quadratique moyenne (EQM)   = {eqm:.3e} N^2")
print(f"Racine EQM (REQM)                  = {reqm:.3e} N")
print(f"Coeff. de corrélation corr(x, y)   = {corr:.5f}")
