from sklearn.datasets import make_moons
import pandas as pd

x, y = make_moons(n_samples=400, noise=0.2, random_state=0)

tableau = pd.DataFrame({"x1": x[:, 0], "x2": x[:, 1], "classe": y})
tableau.to_csv("donnees_deux_lunes.csv", index=False)
