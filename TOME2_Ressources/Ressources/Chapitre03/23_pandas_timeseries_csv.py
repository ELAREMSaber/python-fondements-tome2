import pandas as pd
import matplotlib.pyplot as plt

# Lisibilité en impression monochrome.
plt.rcParams["axes.prop_cycle"] = plt.cycler(color=["0.15", "0.50", "0.30"])
plt.rcParams["boxplot.medianprops.color"] = "0.15"

# Lecture du fichier CSV
df = pd.read_csv("mesures_temperature_journaliere.csv")

# Conversion de la colonne de dates et définition de l'index temporel
df["date"] = pd.to_datetime(df["date"], format="%Y-%m-%d", errors="raise")
df = df.set_index("date").sort_index()

# Calcul d'une moyenne glissante sur 7 jours
df["temperature_moyenne_7j"] = df["temperature_C"].rolling(
    window=7, min_periods=7
).mean()

# Tracé de la série brute et de la moyenne glissante
plt.figure(figsize=(6.4, 4.2))
plt.plot(
    df.index, df["temperature_C"],
    label="Température quotidienne",
    linestyle="-",
    linewidth=1.5,
    marker="o",
    markersize=3,
)

plt.plot(
    df.index, df["temperature_moyenne_7j"],
    label="Moyenne glissante 7 jours",
    linestyle="--",
    linewidth=2.5,
)

# Quelques dates suffisent pour une graduation lisible.
plt.xticks(df.index[::15], df.index[::15].strftime("%d/%m"))
plt.xlabel("Date (2024)")
plt.ylabel("Température (°C)")
plt.title("Série temporelle de température, données synthétiques")
plt.legend()
plt.tight_layout()
plt.show()
