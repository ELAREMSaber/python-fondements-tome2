import pandas as pd

df = pd.read_csv("mesures_ressort_nettoyees.csv")

# Exemple avec les colonnes allongement_m et force_N
corr = df[["allongement_m", "force_N"]].corr()
print(corr)
