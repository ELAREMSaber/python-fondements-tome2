import pandas as pd
import matplotlib.pyplot as plt

# Lisibilité en impression monochrome.
plt.rcParams["axes.prop_cycle"] = plt.cycler(color=["0.15", "0.50", "0.30"])
plt.rcParams["boxplot.medianprops.color"] = "0.15"

df = pd.read_csv("qualite_air_villes.csv")

# Conversion de la colonne de dates et mise en index temporel
df["date"] = pd.to_datetime(df["date"], format="%Y-%m-%d", errors="raise")
df = df.set_index("date").sort_index(kind="stable")

print(df.head())

# Statistiques descriptives par ville pour l'indice AQI
stats_par_ville = df.groupby("ville")["indice_AQI"].describe()
print(stats_par_ville[["count", "mean", "std", "min", "50%", "max"]].round(3))

# Série temporelle pour une ville choisie
ville_ref = "VilleA"
df_ville = df[df["ville"] == ville_ref]

plt.figure(figsize=(6.4, 4.2))
plt.plot(df_ville.index, df_ville["indice_AQI"])
plt.xticks(df_ville.index[::15], df_ville.index[::15].strftime("%d/%m"))
plt.xlabel("Date (2024)")
plt.ylabel("Indicateur synthétique (sans unité)")
plt.title(f"Indicateur fictif pour {ville_ref}")
plt.tight_layout()
plt.show()
