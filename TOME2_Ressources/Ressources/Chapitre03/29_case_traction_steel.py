import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Lisibilité en impression monochrome.
plt.rcParams["axes.prop_cycle"] = plt.cycler(color=["0.15", "0.50", "0.30"])
plt.rcParams["boxplot.medianprops.color"] = "0.15"

df = pd.read_csv("traction_acier.csv", encoding="utf-8")
print(df.head())
df.info()

# Domaine élastique connu dans le générateur, à justifier sur un vrai essai.
masque_elastique = df["deformation"].between(0.0, 0.0012)
df_elastique = df.loc[masque_elastique]
x = df_elastique["deformation"].to_numpy()
y = df_elastique["contrainte_MPa"].to_numpy()
if len(x) < 2 or not (np.isfinite(x).all() and np.isfinite(y).all()):
    raise ValueError(
        "Au moins deux couples de valeurs finies sont nécessaires."
    )
if np.ptp(x) == 0.0:
    raise ValueError("Les abscisses doivent prendre au moins deux valeurs.")

# Ajustement affine : sigma = E * epsilon + sigma0.
coefficients, _, rang, _, _ = np.polyfit(x, y, deg=1, full=True)
if rang != 2:
    raise ValueError(
        "Le rang numérique ne permet pas d'identifier les deux paramètres."
    )
module_estime_mpa, contrainte_initiale_mpa = coefficients
print(f"Nombre de points retenus : {len(x)}")
print(f"Module d'Young estimé E = {module_estime_mpa:.4e} MPa")
print(f"Ordonnée à l'origine sigma0 = {contrainte_initiale_mpa:.2e} MPa")

plt.figure(figsize=(6.4, 4.2))
plt.plot(df["deformation"], df["contrainte_MPa"], "o", markersize=4)
plt.xlabel("Déformation (sans dimension)")
plt.ylabel("Contrainte (MPa)")
plt.title("Essai de traction synthétique")
plt.tight_layout()
plt.show()
