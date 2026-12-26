import numpy as np
import pandas as pd

# Série de dates quotidiennes
dates = pd.date_range(start="2024-01-01", end="2024-03-31", freq="D")

villes = ["VilleA", "VilleB", "VilleC"]

# Niveaux fictifs : aucun indice officiel n'est calculé.
aqi_moyens = {
    "VilleA": 50.0,   # niveau de base faible
    "VilleB": 80.0,   # niveau de base intermédiaire
    "VilleC": 110.0,  # niveau de base élevé
}

generateur = np.random.default_rng(seed=2024)

enregistrements = []

for ville in villes:
    base = aqi_moyens[ville]
    t = np.arange(len(dates))

    # Oscillation de période 30 jours, fixée pour la simulation.
    aqi = (
        base
        + 10.0 * np.sin(2.0 * np.pi * t / 30.0)
        + generateur.normal(loc=0.0, scale=8.0, size=t.size)
    )

    # Bornes choisies pour cet indicateur fictif.
    aqi = np.clip(aqi, a_min=10.0, a_max=200.0)

    # Concentrations fictives en microgrammes par mètre cube.
    # Les dépendances avec l'indicateur sont imposées par construction.
    pm10 = 15.0 + 0.4 * aqi + generateur.normal(loc=0.0, scale=5.0, size=t.size)
    no2 = 10.0 + 0.2 * aqi + generateur.normal(loc=0.0, scale=3.0, size=t.size)

    for date, val_aqi, val_pm10, val_no2 in zip(dates, aqi, pm10, no2):
        enregistrements.append(
            {
                "date": date.strftime("%Y-%m-%d"),
                "ville": ville,
                "indice_AQI": val_aqi,
                "PM10": val_pm10,
                "NO2": val_no2,
            }
        )

df = pd.DataFrame(enregistrements)
df.to_csv("qualite_air_villes.csv", index=False, encoding="utf-8")

print(df.head())
