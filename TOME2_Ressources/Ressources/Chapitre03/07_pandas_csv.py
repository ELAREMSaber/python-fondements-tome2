import pandas as pd

# Lecture du fichier CSV dans un DataFrame
df = pd.read_csv("mesures_ressort.csv")

# Aperçu des premières lignes
print(df.head())

# Informations synthétiques sur les colonnes
df.info()
