import numpy as np
import pandas as pd

# Point de départ : fichier propre
df = pd.read_csv("mesures_ressort.csv")

# Copie de travail
df_brut = df.copy()

# Ajout d'une force proche de la loi de Hooke.
# Un faible bruit simule une erreur de mesure aléatoire.
k = 50.0  # raideur du ressort en N/m

generateur_force = np.random.default_rng(seed=1)
bruit_force_n = generateur_force.normal(
    loc=0.0, scale=0.002, size=len(df_brut)
)

df_brut["force_N"] = k * df_brut["allongement_m"] + bruit_force_n

# Introduction de valeurs manquantes dans la colonne allongement_m
df_brut.loc[2, "allongement_m"] = np.nan
df_brut.loc[5, "allongement_m"] = np.nan

# Introduction de doublons : répétition de la première ligne
df_brut = pd.concat([df_brut, df_brut.iloc[[0]]], ignore_index=True)

# Sauvegarde du fichier brut
df_brut.to_csv("mesures_ressort_brutes.csv", index=False, encoding="utf-8")

print(df_brut.head(8))
