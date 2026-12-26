import numpy as np
import pandas as pd

generateur = np.random.default_rng(seed=123)

# 100 points x dans [-2, 2]
x = generateur.uniform(-2.0, 2.0, size=100)

# Modèle sous-jacent : y = 1.5 * x - 0.3 + bruit
bruit = generateur.normal(loc=0.0, scale=0.2, size=x.size)
y = 1.5 * x - 0.3 + bruit

tableau = pd.DataFrame({"x": x, "y": y})
tableau.to_csv("donnees_regression_simple.csv", index=False)
