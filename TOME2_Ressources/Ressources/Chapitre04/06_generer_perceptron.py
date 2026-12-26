import numpy as np
import pandas as pd

generateur = np.random.default_rng(seed=42)

# Deux nuages proches, puis mélange des observations.
x0 = generateur.normal(loc=[-0.5, -0.5], scale=0.4, size=(50, 2))
x1 = generateur.normal(loc=[0.5, 0.5], scale=0.4, size=(50, 2))
x = np.vstack([x0, x1])
y = np.concatenate([np.zeros(50, dtype=int), np.ones(50, dtype=int)])
ordre = generateur.permutation(len(y))
x, y = x[ordre], y[ordre]

# Cette réalisation est séparée par x1 + x2 = 0.
# Les mêmes lois ne garantissent pas cette propriété à chaque tirage.
marges = (2 * y - 1) * (x[:, 0] + x[:, 1])
assert np.all(marges > 0), "Le tirage n'est pas séparé par la droite choisie."

tableau = pd.DataFrame({"x1": x[:, 0], "x2": x[:, 1], "classe": y})
tableau.to_csv("donnees_perceptron.csv", index=False)
