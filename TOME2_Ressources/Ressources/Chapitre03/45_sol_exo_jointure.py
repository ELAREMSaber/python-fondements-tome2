import pandas as pd

mesures = pd.DataFrame({
    "capteur": ["C1", "C2", "C1", "C3", "C2", "C4"],
    "temperature_brute_C": [20.4, 21.1, 20.9, 19.8, 21.5, 22.0]})
etalonnage = pd.DataFrame({
    "capteur": ["C1", "C2", "C3"],
    "correction_C": [-0.3, 0.2, 0.1]})
# La clé doit être unique dans le référentiel : on le vérifie avant de joindre.
if etalonnage["capteur"].duplicated().any():
    raise ValueError("Un capteur figure plusieurs fois dans le référentiel.")
jointes = mesures.merge(etalonnage, on="capteur", how="left",
                        validate="many_to_one", indicator=True)
inconnues = jointes[jointes["_merge"] == "left_only"]
print("Mesures sans étalonnage :", inconnues["capteur"].tolist())
jointes["temperature_C"] = (jointes["temperature_brute_C"]
                            + jointes["correction_C"])
print(jointes[["capteur", "temperature_brute_C", "temperature_C"]])
# Ce que produirait une clé dupliquée dans le référentiel.
double = pd.concat([etalonnage, etalonnage.iloc[[0]]], ignore_index=True)
print("Lignes sans contrôle :", len(mesures.merge(double, on="capteur")))
