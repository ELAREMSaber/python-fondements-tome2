import numpy as np
import matplotlib.pyplot as plt

from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

# Génération d'un jeu de données 2D non linéairement séparable
x, y = make_moons(
    n_samples=500,      # nombre total de points
    noise=0.2,          # bruit ajouté pour complexifier la séparation
    random_state=42,    # reproductibilité
)

# Séparation apprentissage / test
x_apprentissage, x_test, y_apprentissage, y_test = train_test_split(
    x,
    y,
    test_size=0.2,      # 20 % des données pour le test
    random_state=42,
    shuffle=True,
    stratify=y,
)

# Centrage-réduction des caractéristiques
normalisation = StandardScaler()
# Ajustement sur les seules observations d'apprentissage
normalisation.fit(x_apprentissage)

x_apprentissage_reduit = normalisation.transform(x_apprentissage)
x_test_reduit = normalisation.transform(x_test)

# Visualisation simple de l'ensemble d'apprentissage
plt.figure()
plt.scatter(
    x_apprentissage_reduit[y_apprentissage == 0, 0],
    x_apprentissage_reduit[y_apprentissage == 0, 1],
    marker="o", facecolors="white", edgecolors="black",
    label="Classe 0",
)
plt.scatter(
    x_apprentissage_reduit[y_apprentissage == 1, 0],
    x_apprentissage_reduit[y_apprentissage == 1, 1],
    marker="x", color="black",
    label="Classe 1",
)
plt.xlabel("x1 (normalisé)")
plt.ylabel("x2 (normalisé)")
plt.title("Jeu de données de classification binaire (apprentissage)")
plt.legend()
plt.tight_layout()
plt.savefig("dl_prepare_dataset.pdf", bbox_inches="tight")
plt.show()
