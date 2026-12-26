import pandas as pd

mesures = pd.DataFrame({"capteur": ["C1", "C2", "C3"],
                        "valeur": [10.0, 20.0, 30.0]})
referentiel = pd.DataFrame({"capteur": ["C1", "C2"],
                            "correction": [0.2, -0.1]})
resultat = mesures.merge(referentiel, on="capteur", how="left",
                         validate="many_to_one", indicator=True)
print(resultat["_merge"].value_counts())
