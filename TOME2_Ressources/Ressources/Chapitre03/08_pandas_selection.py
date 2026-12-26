import pandas as pd

df = pd.read_csv("mesures_ressort.csv")

# Accès à une colonne
temps = df["temps_s"]
allongement = df["allongement_m"]

# Sélection par condition logique (filtrage booléen)
df_grand_allongement = df[df["allongement_m"] > 0.002]

# Sélection par étiquettes (loc)
ligne_1 = df.loc[1]                       # ligne d'étiquette 1
sous_ensemble = df.loc[1:3, ["temps_s", "allongement_m"]]

# Sélection par positions (iloc)
premieres_lignes = df.iloc[0:5]          # lignes 0 à 4
premiere_colonne = df.iloc[:, 0]         # toutes les lignes, première colonne

print(df_grand_allongement)
