"""
Projet 13 : Classification non linéaire avec un MLP sur données "deux lunes".

Ce script :
    - génère un jeu de données bidimensionnel non linéairement séparable
      via sklearn.datasets.make_moons ;
    - le découpe en ensembles d'apprentissage et de test ;
    - entraîne une régression logistique et un MLP (perceptron multicouche) ;
    - évalue les modèles (exactitude sur le test) ;
    - trace les frontières de décision pour chaque modèle, avec des styles
      adaptés à une impression en noir et blanc.

Les figures sont enregistrées sous forme de fichiers PNG :
    - t2_proj13_frontiere_logreg.png
    - t2_proj13_frontiere_mlp.png
"""


import matplotlib.pyplot as plt
import numpy as np
from sklearn.datasets import make_moons
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

GRAINE = 42  # pour la reproductibilité

def generer_donnees(
    n_echantillons: int = 500, bruit: float = 0.25
) -> tuple[np.ndarray, np.ndarray]:
    """
    Génère un jeu de données en deux lunes.

    Retour :
        X : tableau (n_echantillons, 2)
        y : labels binaires (0 ou 1)
    """
    X, y = make_moons(
        n_samples=n_echantillons,
        noise=bruit,
        random_state=GRAINE,
    )
    return X, y

def _legende_en_gras(ax) -> None:
    """Met en gras tous les textes de légende d'un axe."""
    leg = ax.get_legend()
    if leg is not None:
        for txt in leg.get_texts():
            txt.set_fontweight("bold")

def tracer_frontiere_decision(
    X: np.ndarray,
    y: np.ndarray,
    modele,
    titre: str,
    nom_fichier: str,
) -> None:
    """
    Trace la frontière de décision d'un modèle sur un plan (x1, x2),
    avec des styles pensés pour une impression en noir et blanc.

    - Fond : probabilité estimée de la classe 1 en niveaux de gris ;
    - Points de la classe 0 : marqueur 'o' ;
    - Points de la classe 1 : marqueur '^'.
    """
    # Grille pour l'affichage de la frontière
    x_min, x_max = X[:, 0].min() - 0.5, X[:, 0].max() + 0.5
    y_min, y_max = X[:, 1].min() - 0.5, X[:, 1].max() + 0.5

    xx, yy = np.meshgrid(
        np.linspace(x_min, x_max, 300),
        np.linspace(y_min, y_max, 300),
    )
    grille = np.c_[xx.ravel(), yy.ravel()]

    # Contrat : classifieur binaire de classes [0, 1], avec predict_proba.
    if not np.array_equal(modele.classes_, [0, 1]):
        raise ValueError("Les classes du modèle doivent être 0 et 1.")
    Z = modele.predict_proba(grille)[:, 1]

    Z = Z.reshape(xx.shape)

    fig, ax = plt.subplots(figsize=(6, 5))

    # Fond en niveau de gris
    contour = ax.contourf(
        xx,
        yy,
        Z,
        levels=np.linspace(0.0, 1.0, 11),
        cmap="Greys",
        alpha=0.8,
    )

    # Frontière de décision principale (niveau 0.5)
    ax.contour(
        xx,
        yy,
        Z,
        levels=[0.5],
        colors="black",
        linewidths=1.5,
        linestyles="--",
    )

    # Nuage de points (style NB)
    X_class0 = X[y == 0]
    X_class1 = X[y == 1]

    ax.scatter(
        X_class0[:, 0],
        X_class0[:, 1],
        c="white",
        edgecolor="black",
        marker="o",
        s=30,
        label="classe 0",
    )
    ax.scatter(
        X_class1[:, 0],
        X_class1[:, 1],
        c="black",
        edgecolor="white",
        marker="^",
        s=30,
        label="classe 1",
    )

    ax.set_xlabel("x1", fontweight="bold")
    ax.set_ylabel("x2", fontweight="bold")
    ax.set_title(titre, fontweight="bold")
    ax.grid(True, linewidth=0.4, linestyle=":")

    ax.legend()
    _legende_en_gras(ax)

    plt.tight_layout()
    plt.savefig(nom_fichier, dpi=300)
    plt.show()

    print(f"Figure enregistrée dans : {nom_fichier}")

def main() -> None:
    # ------------------------------------------------------------
    # 1) Génération des données et découpage train/test
    # ------------------------------------------------------------
    plt.style.use("grayscale")
    plt.rcParams.update({"font.size": 12})
    X, y = generer_donnees(n_echantillons=500, bruit=0.25)

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.3,
        random_state=GRAINE,
        stratify=y,
    )

    # ------------------------------------------------------------
    # 2) Régression logistique (modèle linéaire)
    # ------------------------------------------------------------
    logreg = make_pipeline(StandardScaler(), LogisticRegression())
    logreg.fit(X_train, y_train)

    y_pred_logreg = logreg.predict(X_test)
    acc_logreg = accuracy_score(y_test, y_pred_logreg)

    # ------------------------------------------------------------
    # 3) MLP (perceptron multicouche) pour classification non linéaire
    # ------------------------------------------------------------
    mlp = make_pipeline(
        StandardScaler(),
        MLPClassifier(
            hidden_layer_sizes=(20, 20),
            activation="tanh",
            solver="adam",
            max_iter=3000,
            random_state=GRAINE,
        ),
    )
    mlp.fit(X_train, y_train)

    y_pred_mlp = mlp.predict(X_test)
    acc_mlp = accuracy_score(y_test, y_pred_mlp)

    # Affichage des performances
    print("=== Performances sur l'ensemble de test ===")
    print(f"Régression logistique : exactitude = {acc_logreg:.3f}")
    print(f"MLP (20-20, activation tanh) : exactitude = {acc_mlp:.3f}")
    print()

    # ------------------------------------------------------------
    # 4) Tracés des frontières de décision
    # ------------------------------------------------------------
    tracer_frontiere_decision(
        X,
        y,
        logreg,
        titre="Frontière de décision - Régression logistique",
        nom_fichier="t2_proj13_frontiere_logreg.png",
    )

    tracer_frontiere_decision(
        X,
        y,
        mlp,
        titre="Frontière de décision - MLP",
        nom_fichier="t2_proj13_frontiere_mlp.png",
    )

if __name__ == "__main__":
    main()
