import pandas as pd

df = pd.read_csv("mesures_temperature_journaliere.csv")

# Conversion d'une colonne en type numérique (avec gestion des erreurs)
temperature_numerique = pd.to_numeric(
    df["temperature_C"], errors="coerce"
)
conversion_impossible = (
    df["temperature_C"].notna() & temperature_numerique.isna()
)
if conversion_impossible.any():
    print("Valeurs non convertibles :")
    print(df.loc[conversion_impossible, ["date", "temperature_C"]])
df["temperature_C"] = temperature_numerique

# Conversion d'une colonne en dates
df["date"] = pd.to_datetime(df["date"], format="%Y-%m-%d", errors="raise")

# Utilisation de la date comme index
df = df.set_index("date").sort_index()

df.info()
