import numpy as np
import pandas as pd

df = pd.read_csv("qualite_air_villes.csv")
df_ville = df[df["ville"] == "VilleA"]
indicateur = df_ville["indice_AQI"].to_numpy()

def residus_lineaires(y, x):
    """Retire de y la composante affine ajustée en fonction de x."""
    a, b = np.polyfit(x, y, deg=1)
    return y - (a * x + b)

pm10 = df_ville["PM10"].to_numpy()
no2 = df_ville["NO2"].to_numpy()
r_pm10 = residus_lineaires(pm10, indicateur)
r_no2 = residus_lineaires(no2, indicateur)
print(f"Corrélation PM10-NO2 : {np.corrcoef(pm10, no2)[0, 1]:.3f}")
print(f"Corrélation des résidus : {np.corrcoef(r_pm10, r_no2)[0, 1]:.3f}")
