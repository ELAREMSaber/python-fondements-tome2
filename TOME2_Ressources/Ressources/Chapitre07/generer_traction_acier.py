"""Données synthétiques de traction du chapitre 3."""

import numpy as np
import pandas as pd

# Paramètres du modèle bilinéaire fictif.
module_young_mpa = 210_000.0
deformation_limite = 0.0012
contrainte_limite_mpa = module_young_mpa * deformation_limite
pente_apres_limite_mpa = 10_000.0  # pente en déformation totale

temps_s = np.linspace(0.0, 100.0, 80)
deformation = np.linspace(0.0, 0.02, temps_s.size)

# Continuité de la contrainte au changement de pente.
contrainte_theorique_mpa = np.where(
    deformation <= deformation_limite,
    module_young_mpa * deformation,
    contrainte_limite_mpa
    + pente_apres_limite_mpa * (deformation - deformation_limite),
)

generateur = np.random.default_rng(seed=123)
bruit_mpa = generateur.normal(0.0, 5.0, size=deformation.size)
contrainte_mpa = contrainte_theorique_mpa + bruit_mpa

df = pd.DataFrame({
    "temps_s": temps_s,
    "deformation": deformation,
    "contrainte_MPa": contrainte_mpa,
})
df.to_csv("traction_acier.csv", index=False, encoding="utf-8")
print(df.head())
