import pandas as pd

# (1) Lecture du fichier CSV dans un DataFrame
df = pd.read_csv("mesures_ressort.csv")

# (2) Aperçu du contenu : quelques lignes et informations générales
print(df.head())
df.info()

# (3) Extraction de la colonne allongement_m et statistiques de base
allongement = df["allongement_m"]

moyenne = allongement.mean()
ecart_type = allongement.std(ddof=1)

print(f"Moyenne de l'allongement   = {moyenne:.4e} m")
print(f"Écart type de l'allongement = {ecart_type:.4e} m")

# (4) Filtrage des lignes avec allongement supérieur à un seuil
seuil = 2.5e-3  # 2.5 x 10^{-3} m
df_allongement_eleve = df[allongement > seuil]

print("Lignes avec allongement supérieur au seuil :")
print(df_allongement_eleve)
