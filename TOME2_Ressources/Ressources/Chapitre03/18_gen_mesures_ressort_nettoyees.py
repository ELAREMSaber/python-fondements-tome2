import pandas as pd

# Lecture des données brutes contenant valeurs manquantes et doublons
df_brut = pd.read_csv("mesures_ressort_brutes.csv")

# Suppression des lignes contenant au moins une valeur manquante
df_sans_na = df_brut.dropna().copy()

# Suppression des doublons exacts
df_nettoye = df_sans_na.drop_duplicates().copy()

# Sauvegarde du fichier nettoyé
df_nettoye.to_csv("mesures_ressort_nettoyees.csv", index=False, encoding="utf-8")

print(df_nettoye.head())
