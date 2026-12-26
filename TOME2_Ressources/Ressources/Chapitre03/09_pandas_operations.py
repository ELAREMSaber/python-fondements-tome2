import pandas as pd

df = pd.read_csv("mesures_ressort.csv")

# Statistiques descriptives sur les colonnes numériques
stats = df.describe()
print(stats)

# Création d'une nouvelle colonne par changement d'unité
df["allongement_mm"] = 1000.0 * df["allongement_m"]

# Tri des lignes selon l'allongement
df_trie = df.sort_values(by="allongement_m")

print(df_trie.head())
