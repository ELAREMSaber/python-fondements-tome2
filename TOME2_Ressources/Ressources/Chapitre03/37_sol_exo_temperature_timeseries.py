import pandas as pd
import matplotlib.pyplot as plt

# Lisibilité en impression monochrome.
plt.rcParams["axes.prop_cycle"] = plt.cycler(color=["0.15", "0.50", "0.30"])
plt.rcParams["boxplot.medianprops.color"] = "0.15"

# (1) Lecture du fichier et définition de l'index temporel
df = pd.read_csv("mesures_temperature_journaliere.csv")

df["date"] = pd.to_datetime(df["date"], format="%Y-%m-%d", errors="raise")
df = df.set_index("date").sort_index()

df.info()

# (2) Sélection des mesures du mois de janvier 2024
df_janvier = df.loc["2024-01-01":"2024-01-31"]
print(df_janvier.head())

# (3) Températures moyennes mensuelles (fréquence fin de mois)
moyennes_mensuelles = df["temperature_C"].resample(
    pd.offsets.MonthEnd(), closed="right", label="right"
).mean()
print(moyennes_mensuelles)

# (4) Représentation graphique combinée
plt.figure(figsize=(6.4, 4.2))

# Série quotidienne : courbe fine avec marqueurs
plt.plot(
    df.index, df["temperature_C"].to_numpy(),
    label="Température quotidienne",
    linestyle="-",
    linewidth=1.3,
    marker="o",
    markersize=3,
)

# Les moyennes sont placées à leur étiquette de fin de mois.
plt.plot(
    moyennes_mensuelles.index, moyennes_mensuelles.to_numpy(),
    label="Moyenne mensuelle", linestyle="--", marker="s", linewidth=2.2,
)
# Quelques dates suffisent pour une graduation lisible.
plt.xticks(df.index[::15], df.index[::15].strftime("%d/%m"))
plt.xlabel("Date (2024)")
plt.ylabel("Température (°C)")
plt.title("Températures quotidiennes et moyennes mensuelles")
plt.legend()
plt.tight_layout()
plt.show()
