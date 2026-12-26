import pandas as pd
import matplotlib.pyplot as plt

# Lisibilité en impression monochrome.
plt.rcParams["axes.prop_cycle"] = plt.cycler(color=["0.15", "0.50", "0.30"])
plt.rcParams["boxplot.medianprops.color"] = "0.15"

# (1) Lecture des données nettoyées
df = pd.read_csv("mesures_ressort_nettoyees.csv")

# Résumé statistique complet sur les colonnes numériques
stats = df.describe()
print(stats)

# (2) Statistiques explicites sur la colonne allongement_m
allongement = df["allongement_m"]

moyenne = allongement.mean()
mediane = allongement.median()
ecart_type = allongement.std(ddof=1)

print(f"Moyenne    = {moyenne:.4e} m")
print(f"Médiane    = {mediane:.4e} m")
print(f"Écart type = {ecart_type:.4e} m")

# (3) Histogramme et boîte à moustaches
plt.figure(figsize=(6.4, 4.2))
# Quatre classes pour neuf observations.
plt.hist(allongement, bins=4, edgecolor="white")
plt.xlabel("Allongement (m)")
plt.ylabel("Effectif")
plt.title("Distribution des allongements du ressort")

plt.tight_layout()

plt.figure(figsize=(6.4, 4.2))
plt.boxplot(allongement, whis=1.5)
plt.xticks([1], ["Mesures conservées"])
plt.ylabel("Allongement (m)")
plt.title("Boîte à moustaches des allongements du ressort")

plt.tight_layout()
plt.show()
