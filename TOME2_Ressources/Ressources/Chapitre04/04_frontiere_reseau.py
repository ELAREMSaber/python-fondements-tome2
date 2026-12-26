import numpy as np
import matplotlib.pyplot as plt

from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neural_network import MLPClassifier

# Génération et préparation des données
x, y = make_moons(n_samples=500, noise=0.2, random_state=42)
x_apprentissage, x_test, y_apprentissage, y_test = train_test_split(
    x, y, test_size=0.2, random_state=42, shuffle=True, stratify=y
)

normalisation = StandardScaler()
normalisation.fit(x_apprentissage)
x_apprentissage_reduit = normalisation.transform(x_apprentissage)

# Entraînement du MLP utilisé pour la frontière de décision
reseau = MLPClassifier(
    hidden_layer_sizes=(20, 20),
    activation="relu",
    solver="adam",
    max_iter=2000,
    random_state=42,
)
reseau.fit(x_apprentissage_reduit, y_apprentissage)

# Construction d'une grille 2D couvrant l'espace des caractéristiques
x_min = x_apprentissage_reduit[:, 0].min() - 1.0
x_max = x_apprentissage_reduit[:, 0].max() + 1.0
y_min = x_apprentissage_reduit[:, 1].min() - 1.0
y_max = x_apprentissage_reduit[:, 1].max() + 1.0

grille_x, grille_y = np.meshgrid(
    np.linspace(x_min, x_max, 200),
    np.linspace(y_min, y_max, 200),
)

# Prédiction de la classe pour chaque point de la grille
classes_grille = reseau.predict(np.c_[grille_x.ravel(), grille_y.ravel()])
classes_grille = classes_grille.reshape(grille_x.shape)

plt.figure()

# Carte de décision en niveaux de gris
plt.contourf(grille_x, grille_y, classes_grille,
             levels=[-0.5, 0.5, 1.5], colors=["0.94", "0.76"])

# Points d'apprentissage (deux marqueurs différents)
plt.scatter(
    x_apprentissage_reduit[y_apprentissage == 0, 0],
    x_apprentissage_reduit[y_apprentissage == 0, 1],
    marker="o", facecolors="white", edgecolors="black",
    label="Classe 0 (apprentissage)",
)
plt.scatter(
    x_apprentissage_reduit[y_apprentissage == 1, 0],
    x_apprentissage_reduit[y_apprentissage == 1, 1],
    marker="x", color="black",
    label="Classe 1 (apprentissage)",
)

plt.xlabel("x1 (normalisé)")
plt.ylabel("x2 (normalisé)")
plt.title("Frontière de décision apprise par un MLP")
plt.legend()
plt.tight_layout()
plt.savefig("T2_DL_mlp_decision_boundary.pdf", bbox_inches="tight")
plt.show()
