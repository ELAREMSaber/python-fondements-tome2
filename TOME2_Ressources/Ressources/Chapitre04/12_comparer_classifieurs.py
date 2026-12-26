import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import accuracy_score

# --------------------------------------------------------------------
# (1) Lecture du jeu de données "deux lunes"
# --------------------------------------------------------------------
tableau = pd.read_csv("donnees_deux_lunes.csv")

x = tableau[["x1", "x2"]].values
y = tableau["classe"].values

# --------------------------------------------------------------------
# (2) Séparation apprentissage / test
# --------------------------------------------------------------------
x_apprentissage, x_test, y_apprentissage, y_test = train_test_split(
    x,
    y,
    test_size=0.2,
    random_state=0,
    stratify=y,
)

# --------------------------------------------------------------------
# (3) Modèle linéaire : régression logistique
# --------------------------------------------------------------------
classifieur_lineaire = LogisticRegression()
classifieur_lineaire.fit(x_apprentissage, y_apprentissage)

predictions_lineaires = classifieur_lineaire.predict(x_test)
exactitude_lineaire = accuracy_score(y_test, predictions_lineaires)
print(f"Exactitude du modèle linéaire sur le test : {exactitude_lineaire:.3f}")

# --------------------------------------------------------------------
# (4) Modèle non linéaire : MLPClassifier
# --------------------------------------------------------------------
reseau = MLPClassifier(
    hidden_layer_sizes=(20, 20),
    activation="relu",
    max_iter=2000,
    random_state=0,
)
reseau.fit(x_apprentissage, y_apprentissage)

predictions_reseau = reseau.predict(x_test)
exactitude_reseau = accuracy_score(y_test, predictions_reseau)
print(f"Exactitude du MLP sur le test           : {exactitude_reseau:.3f}")
# Comparaison appariée : chaque modèle prédit les mêmes observations.
correct_lineaire = predictions_lineaires == y_test
correct_reseau = predictions_reseau == y_test
gains = np.count_nonzero(correct_reseau & ~correct_lineaire)
pertes = np.count_nonzero(correct_lineaire & ~correct_reseau)
print(f"Erreurs corrigées par le MLP : {gains} ; nouvelles erreurs : {pertes}")

# --------------------------------------------------------------------
# (5) Fonction utilitaire pour tracer la frontière de décision
# --------------------------------------------------------------------
def tracer_frontiere_decision(classifieur, x, y, titre, nom_fichier):
    """Représente les régions prédites et les classes observées sur une grille."""
    # Grille régulière couvrant le domaine des données
    x_min, x_max = x[:, 0].min() - 0.5, x[:, 0].max() + 0.5
    y_min, y_max = x[:, 1].min() - 0.5, x[:, 1].max() + 0.5

    grille_x, grille_y = np.meshgrid(
        np.linspace(x_min, x_max, 300),
        np.linspace(y_min, y_max, 300),
    )

    # Prédictions sur la grille
    grille = np.c_[grille_x.ravel(), grille_y.ravel()]
    classes_grille = classifieur.predict(grille)
    classes_grille = classes_grille.reshape(grille_x.shape)

    # Tracé de la frontière (contours) et du nuage de points
    plt.figure()
    plt.contourf(grille_x, grille_y, classes_grille,
                 levels=[-0.5, 0.5, 1.5], colors=["0.94", "0.76"])
    plt.contour(grille_x, grille_y, classes_grille,
                levels=[0.5], colors="k", linewidths=1.2)

    # Le remplissage distingue les classes vraies, indépendamment du fond prédit.
    for classe, teinte in ((0, "black"), (1, "white")):
        selection = y == classe
        plt.scatter(x[selection, 0], x[selection, 1], s=20,
                    facecolors=teinte, edgecolors="black", label=f"Classe {classe}")
    plt.legend()

    plt.xlabel("x1")
    plt.ylabel("x2")
    plt.title(titre)
    plt.tight_layout()
    plt.savefig(nom_fichier, bbox_inches="tight")
    plt.show()

# --------------------------------------------------------------------
# (6) Visualisation des frontières de décision
# --------------------------------------------------------------------
tracer_frontiere_decision(
    classifieur_lineaire, x, y,
    titre="Modèle linéaire (régression logistique)",
    nom_fichier="T2_DL_Sol_Ex4_linear.pdf"
)

tracer_frontiere_decision(
    reseau, x, y,
    titre="MLP (couches cachées non linéaires)",
    nom_fichier="T2_DL_Sol_Ex4_mlp.pdf"
)
