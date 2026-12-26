import numpy as np
import pandas as pd  # Tableaux de données nommées

# Series : vecteur étiqueté
mesures = pd.Series(
    data=[1.2, 1.5, 1.7, 1.6],
    index=["essai1", "essai2", "essai3", "essai4"]
)

# DataFrame : tableau de données
donnees = {
    "temps_s": [0.0, 1.0, 2.0, 3.0],
    "position_m": [0.0, 0.8, 1.9, 3.1],
    "vitesse_m_s": [np.nan, 0.8, 1.1, 1.2],
}
df = pd.DataFrame(donnees)

print(mesures)
print(df)
