import numpy as np
import pandas as pd

# Génération d'une série de dates quotidiennes
dates = pd.date_range(start="2024-01-01", end="2024-03-31", freq="D")
t = np.arange(len(dates))

# Température synthétique : tendance, oscillation de 30 jours et bruit
generateur = np.random.default_rng(seed=123)
temperature_c = (
    5.0
    + 0.03 * t
    + 3.0 * np.sin(2 * np.pi * t / 30.0)
    + generateur.normal(loc=0.0, scale=0.7, size=t.size)
)

df = pd.DataFrame(
    {
        "date": dates.strftime("%Y-%m-%d"),
        "temperature_C": temperature_c,
    }
)

df.to_csv("mesures_temperature_journaliere.csv", index=False, encoding="utf-8")
print(df.head())
