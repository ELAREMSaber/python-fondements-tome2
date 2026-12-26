import numpy as np
import pandas as pd
from scipy import stats

def ajuster_droite(x, y, niveau=0.95):
    """Renvoie la pente, le biais, l'erreur type et l'intervalle."""
    x = np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float)
    if x.ndim != 1 or y.ndim != 1:
        raise ValueError("Les entrées doivent être des vecteurs.")
    if not 0.0 < niveau < 1.0:
        raise ValueError("Le niveau doit être entre 0 et 1.")
    n = len(x)
    if n < 3 or len(y) != n:
        raise ValueError("Au moins trois couples sont nécessaires.")
    if not (np.isfinite(x).all() and np.isfinite(y).all()):
        raise ValueError("Les données doivent être finies.")
    ecarts_x = x - x.mean()
    sxx = ecarts_x @ ecarts_x
    if sxx == 0.0:
        raise ValueError("Il faut au moins deux abscisses distinctes.")
    a = (ecarts_x @ (y - y.mean())) / sxx
    b = y.mean() - a * x.mean()
    residus = y - (a * x + b)
    s = np.sqrt(residus @ residus / (n - 2))   # écart type estimé du bruit
    erreur_type_a = s / np.sqrt(sxx)
    t = stats.t.ppf(0.5 + niveau / 2, df=n - 2)
    intervalle = (a - t * erreur_type_a, a + t * erreur_type_a)
    return a, b, erreur_type_a, intervalle

df = pd.read_csv("mesures_ressort_nettoyees.csv")
k, _, erreur_k, (k_bas, k_haut) = ajuster_droite(df["allongement_m"],
                                                 df["force_N"])
print(f"Raideur k = {k:.2f} N/m, erreur type {erreur_k:.2f} N/m")
print(f"Intervalle à 95 % : [{k_bas:.2f} ; {k_haut:.2f}] N/m")
