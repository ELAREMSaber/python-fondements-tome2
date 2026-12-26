import pandas as pd

# Données issues du fichier nettoyé
df = pd.read_csv("mesures_ressort_nettoyees.csv")

# Résumé statistique global
stats = df.describe()
print(stats)

# Mesures de tendance centrale et de dispersion pour l'allongement
moyenne = df["allongement_m"].mean()
mediane = df["allongement_m"].median()
ecart_type = df["allongement_m"].std(ddof=1)

print(f"Moyenne    = {moyenne:.4e} m")
print(f"Médiane    = {mediane:.4e} m")
print(f"Écart type = {ecart_type:.4e} m")
