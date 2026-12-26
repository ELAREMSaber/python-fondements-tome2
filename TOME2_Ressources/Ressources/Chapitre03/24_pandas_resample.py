import pandas as pd

df = pd.read_csv("mesures_temperature_journaliere.csv")
df["date"] = pd.to_datetime(df["date"], format="%Y-%m-%d", errors="raise")
df = df.set_index("date").sort_index()

# Moyennes mensuelles des températures
moyennes_mensuelles = df["temperature_C"].resample(
    pd.offsets.MonthEnd(), closed="right", label="right"
).mean()
print(moyennes_mensuelles)
