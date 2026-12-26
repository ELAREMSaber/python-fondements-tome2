import pandas as pd

df = pd.read_csv("mesures_ressort_brutes.csv")

# Nombre de valeurs manquantes par colonne
nb_manquantes = df.isna().sum()
print(nb_manquantes)

# 1) Suppression des lignes contenant au moins une valeur manquante
df_sans_na = df.dropna()

# 2) Démonstration d'imputation, après retrait de la copie connue.
# Cette option ne sera pas utilisée pour l'ajustement du ressort.
df_impute = df.drop_duplicates().copy()
df_impute["allongement_m"] = df_impute["allongement_m"].fillna(
    df_impute["allongement_m"].mean()
)
