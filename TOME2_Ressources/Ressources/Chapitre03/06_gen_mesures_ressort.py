import numpy as np
import pandas as pd

# Grille de temps (en secondes)
temps_s = np.arange(0.0, 5.5, 0.5)  # 0.0, 0.5, ..., 5.0

# Allongement en mètres (modèle linéaire + bruit gaussien)
generateur = np.random.default_rng(seed=42)
allongement_m = 0.001 * temps_s + generateur.normal(
    loc=0.0, scale=0.0002, size=temps_s.size
)

# On évite les valeurs négatives dues au bruit
allongement_m = np.clip(allongement_m, a_min=0.0, a_max=None)

# Construction du DataFrame et sauvegarde
df = pd.DataFrame({
    "temps_s": temps_s,
    "allongement_m": allongement_m,
})
df.to_csv("mesures_ressort.csv", index=False, encoding="utf-8")

print(df.head())
