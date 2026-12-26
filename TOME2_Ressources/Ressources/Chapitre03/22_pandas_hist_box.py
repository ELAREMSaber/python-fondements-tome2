import pandas as pd
import matplotlib.pyplot as plt

# Lisibilité en impression monochrome.
plt.rcParams["axes.prop_cycle"] = plt.cycler(color=["0.15", "0.50", "0.30"])
plt.rcParams["boxplot.medianprops.color"] = "0.15"

df = pd.read_csv("mesures_ressort_nettoyees.csv")

# Histogramme de l'allongement
plt.figure(figsize=(6.4, 4.2))
plt.hist(df["allongement_m"], bins=4, edgecolor="white")
plt.xlabel("Allongement (m)")
plt.ylabel("Effectif")
plt.title("Distribution des allongements du ressort")

# Boîte à moustaches : repérage graphique, pas diagnostic d'erreur
plt.tight_layout()

plt.figure(figsize=(6.4, 4.2))
plt.boxplot(df["allongement_m"], whis=1.5)
plt.xticks([1], ["Mesures conservées"])
plt.ylabel("Allongement (m)")
plt.title("Boîte à moustaches des allongements du ressort")

plt.tight_layout()
plt.show()
