import pandas as pd

df = pd.read_csv("mesures_ressort_brutes.csv")

# Nombre de doublons exacts (toutes les colonnes identiques)
nb_doublons = df.duplicated().sum()
print("Nombre de doublons :", nb_doublons)

# Suppression des doublons
df_sans_doublons = df.drop_duplicates()
