import pandas as pd
import matplotlib.pyplot as plt

# Lisibilité en impression monochrome.
plt.rcParams["axes.prop_cycle"] = plt.cycler(color=["0.15", "0.50", "0.30"])
plt.rcParams["boxplot.medianprops.color"] = "0.15"

df = pd.read_csv("mesures_ressort_nettoyees.csv")

# Courbe allongement en fonction du temps
plt.figure(figsize=(6.4, 4.2))
plt.plot(df["temps_s"], df["allongement_m"], marker="o")
plt.xlabel("Temps (s)")
plt.ylabel("Allongement (m)")
plt.title("Allongement du ressort en fonction du temps")

plt.tight_layout()

# Le fichier nettoyé contient la force et l'allongement associés.
plt.figure(figsize=(6.4, 4.2))
plt.scatter(df["allongement_m"], df["force_N"])
plt.xlabel("Allongement (m)")
plt.ylabel("Force (N)")
plt.title("Relation force-allongement simulée")

plt.tight_layout()
plt.show()
