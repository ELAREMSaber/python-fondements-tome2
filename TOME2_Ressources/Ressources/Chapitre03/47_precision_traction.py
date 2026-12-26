"""Compare la précision d'une pente sur un même domaine élastique."""

import numpy as np
from scipy import stats

generateur = np.random.default_rng(seed=2026)
module_young_mpa = 210_000.0
ecart_type_bruit_mpa = 5.0
print("n      E (MPa)    erreur type (MPa)    intervalle à 95 % (MPa)")

for effectif in (5, 50, 200):
    deformation = np.linspace(0.0, 0.0012, effectif)
    contrainte = module_young_mpa * deformation + generateur.normal(
        0.0, ecart_type_bruit_mpa, size=effectif)
    matrice = np.column_stack([deformation, np.ones(effectif)])
    pente, constante = np.linalg.lstsq(matrice, contrainte, rcond=None)[0]
    residus = contrainte - (pente * deformation + constante)
    sxx = np.sum((deformation - deformation.mean()) ** 2)
    bruit_estime = np.sqrt(residus @ residus / (effectif - 2))
    erreur_type = bruit_estime / np.sqrt(sxx)
    demi_largeur = stats.t.ppf(0.975, df=effectif - 2) * erreur_type
    print(f"{effectif:<3}    {pente:7.0f}          {erreur_type:5.0f}          "
          f"[{pente - demi_largeur:.0f} ; {pente + demi_largeur:.0f}]")
