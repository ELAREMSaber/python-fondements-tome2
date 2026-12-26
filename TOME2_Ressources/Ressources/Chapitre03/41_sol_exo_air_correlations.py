import pandas as pd
import matplotlib.pyplot as plt

# Lisibilité en impression monochrome.
plt.rcParams["axes.prop_cycle"] = plt.cycler(color=["0.15", "0.50", "0.30"])
plt.rcParams["boxplot.medianprops.color"] = "0.15"

# Lecture du fichier complet
df = pd.read_csv("qualite_air_villes.csv")

# (1) Restriction à une ville donnée
ville_ref = "VilleA"
df_ville = df[df["ville"] == ville_ref].copy()

# Matrice de corrélation entre AQI, PM10 et NO2
colonnes = ["indice_AQI", "PM10", "NO2"]
corr = df_ville[colonnes].corr()
print("Matrice de corrélation pour", ville_ref)
print(corr)

# Nuages de points pour examiner la forme de la liaison
plt.figure(figsize=(6.4, 4.2))
plt.scatter(df_ville["indice_AQI"], df_ville["PM10"])
plt.xlabel("Indicateur synthétique (sans unité)")
plt.ylabel(r"PM10 simulées ($\mu$g/m$^3$)")
plt.title(f"PM10 et indicateur fictif ({ville_ref})")
plt.tight_layout()
plt.show()

# NO2 en fonction de l'indicateur
plt.figure(figsize=(6.4, 4.2))
plt.scatter(df_ville["indice_AQI"], df_ville["NO2"])
plt.xlabel("Indicateur synthétique (sans unité)")
plt.ylabel(r"NO$_2$ simulé ($\mu$g/m$^3$)")
plt.title(f"NO2 et indicateur fictif ({ville_ref})")
plt.tight_layout()
plt.show()
