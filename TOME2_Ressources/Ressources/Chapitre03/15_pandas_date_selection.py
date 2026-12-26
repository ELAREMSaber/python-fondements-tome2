import pandas as pd

df = pd.read_csv("mesures_temperature_journaliere.csv")

# Conversion explicite des types
df["temperature_C"] = pd.to_numeric(df["temperature_C"], errors="raise")
df["date"] = pd.to_datetime(df["date"], format="%Y-%m-%d", errors="raise")
df = df.set_index("date").sort_index()

# Sélection des mesures entre deux dates
df_intervalle = df.loc["2024-01-01":"2024-01-31"]

# Chaque moyenne porte sur les observations du mois civil.
moyennes_mensuelles = df["temperature_C"].resample(
    pd.offsets.MonthEnd(), closed="right", label="right"
).mean()
print(moyennes_mensuelles)
