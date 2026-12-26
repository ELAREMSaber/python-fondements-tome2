import pandas as pd

# (1) Chargement du fichier brut contenant valeurs manquantes et doublons
df = pd.read_csv("mesures_ressort_brutes.csv")

print("Aperçu des données brutes :")
print(df.head())
print()

# Nombre total de lignes initial
n_initial = len(df)
print(f"Nombre de lignes initial : {n_initial}")

# (2) Nombre de valeurs manquantes par colonne
nb_manquantes = df.isna().sum()
print("\nNombre de valeurs manquantes par colonne :")
print(nb_manquantes)

# (3) Suppression des lignes contenant au moins une valeur manquante
df_sans_na = df.dropna()
n_sans_na = len(df_sans_na)
print(f"\nNombre de lignes après suppression des valeurs manquantes : {n_sans_na}")

# (4) Détection et suppression des doublons exacts
nb_doublons = df_sans_na.duplicated().sum()
print(f"\nNombre de doublons exacts dans df_sans_na : {nb_doublons}")

df_sans_doublons = df_sans_na.drop_duplicates()
n_sans_doublons = len(df_sans_doublons)
print(f"Nombre de lignes après suppression des doublons : {n_sans_doublons}")

print("\nAperçu des données nettoyées :")
print(df_sans_doublons.head())
