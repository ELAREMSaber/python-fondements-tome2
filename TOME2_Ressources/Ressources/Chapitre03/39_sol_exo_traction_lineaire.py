import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Lisibilité en impression monochrome.
plt.rcParams["axes.prop_cycle"] = plt.cycler(color=["0.15", "0.50", "0.30"])
plt.rcParams["boxplot.medianprops.color"] = "0.15"

df = pd.read_csv("traction_acier.csv", encoding="utf-8")

# (1) Courbe complète : visualiser avant de choisir le domaine du modèle.
plt.figure(figsize=(6.4, 4.2))
plt.plot(df["deformation"], df["contrainte_MPa"], "o", markersize=4)
plt.xlabel("Déformation (sans dimension)")
plt.ylabel("Contrainte (MPa)")
plt.title("Essai de traction synthétique : courbe complète")
plt.tight_layout()
plt.show()

# (2) La borne 0.0012 est connue par construction dans cette simulation.
df_elastique = df.loc[df["deformation"].between(0.0, 0.0012)]
x = df_elastique["deformation"].to_numpy()
y = df_elastique["contrainte_MPa"].to_numpy()
if len(x) < 2 or not (np.isfinite(x).all() and np.isfinite(y).all()):
    raise ValueError(
        "Au moins deux couples de valeurs finies sont nécessaires."
    )
if np.ptp(x) == 0.0:
    raise ValueError("Les abscisses doivent prendre au moins deux valeurs.")

# (3) Deux paramètres libres : pente et ordonnée à l'origine.
coefficients, _, rang, _, _ = np.polyfit(x, y, deg=1, full=True)
if rang != 2:
    raise ValueError(
        "Le rang numérique ne permet pas d'identifier les deux paramètres."
    )
module_estime_mpa, contrainte_initiale_mpa = coefficients
print(f"Nombre de points retenus : {len(x)}")
print(f"Module d'Young estimé E = {module_estime_mpa:.4e} MPa")
print(f"Ordonnée à l'origine sigma0 = {contrainte_initiale_mpa:.2e} MPa")

# Comparaison avec le paramètre connu du générateur.
module_reference_mpa = 210_000.0
ecart_relatif_pct = 100.0 * (module_estime_mpa / module_reference_mpa - 1.0)
print(f"Écart relatif au paramètre du générateur = {ecart_relatif_pct:.2f} %")

# (4) Ne pas prolonger la droite hors du domaine effectivement ajusté.
deformation_lisse = np.linspace(x.min(), x.max(), 100)
contrainte_lisse_mpa = (
    module_estime_mpa * deformation_lisse + contrainte_initiale_mpa
)
plt.figure(figsize=(6.4, 4.2))
plt.plot(x, y, "o", label="Données synthétiques (zone élastique)")
plt.plot(
    deformation_lisse, contrainte_lisse_mpa,
    linestyle="-", linewidth=2.0, label="Ajustement affine",
)
plt.xlabel("Déformation (sans dimension)")
plt.ylabel("Contrainte (MPa)")
plt.title("Ajustement dans la zone élastique")
plt.legend()
plt.tight_layout()
plt.show()
