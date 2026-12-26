import pandas as pd
import matplotlib.pyplot as plt

# Lisibilité en impression monochrome.
plt.rcParams["axes.prop_cycle"] = plt.cycler(color=["0.15", "0.50", "0.30"])
plt.rcParams["boxplot.medianprops.color"] = "0.15"

df = pd.read_csv("qualite_air_villes.csv")

# Boîte à moustaches de l'indice AQI par ville
plt.figure(figsize=(6.4, 4.2))
df.boxplot(
    column="indice_AQI", by="ville", ax=plt.gca(),
    color={"boxes": "0.15", "whiskers": "0.15",
           "medians": "0.15", "caps": "0.15"},
)
plt.ylabel("Indicateur synthétique (sans unité)")
plt.title("Comparaison des trois villes fictives")
plt.suptitle("")  # suppression du titre superflu ajouté par boxplot
plt.tight_layout()
plt.show()
