"""
Projet 14 : Reconnaissance de chiffres manuscrits avec le jeu de données 'digits'.

Ce script :
    - charge le jeu de données 'digits' de scikit-learn ;
    - visualise quelques exemples d'images ;
    - sépare les données en ensembles d'apprentissage et de test ;
    - met à l'échelle les caractéristiques ;
    - entraîne deux classifieurs :
          * Régression logistique (référence linéaire) ;
          * Perceptron multicouche (MLP) ;
    - évalue les performances sur le jeu de test ;
    - trace une matrice de confusion ;
    - affiche quelques exemples de chiffres mal classés.

Les figures sont sauvegardées en noir et blanc dans des fichiers PNG.
"""


import numpy as np
import matplotlib.pyplot as plt

from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import (
    classification_report,
    confusion_matrix,
    ConfusionMatrixDisplay,
)

def charger_digits() -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """
    Charge le jeu de données 'digits' et renvoie :
        - images : tableau (n_samples, 8, 8) des images en niveaux de gris ;
        - X      : tableau (n_samples, 64) des images aplaties ;
        - y      : vecteur des étiquettes (0 à 9).
    """
    digits = load_digits()
    images = digits.images           # (n_samples, 8, 8)
    X = digits.data                  # (n_samples, 64)
    y = digits.target                # (n_samples,)
    return images, X, y

def afficher_exemples(
    images: np.ndarray, y: np.ndarray, n_exemples: int = 10
) -> None:
    """
    Affiche quelques exemples d'images de chiffres avec leurs étiquettes.
    Les images sont affichées en niveaux de gris (lisibles en impression NB).
    """
    if type(n_exemples) is not int or n_exemples < 1:
        raise ValueError("n_exemples doit être un entier strictement positif.")
    n_exemples = min(n_exemples, len(images), len(y))
    if n_exemples == 0:
        raise ValueError("Aucune image étiquetée à afficher.")
    ncols = (n_exemples + 1) // 2
    fig, axes = plt.subplots(2, ncols, figsize=(1.8 * ncols, 4), squeeze=False)
    axes = axes.ravel()

    for i in range(n_exemples):
        axes[i].imshow(images[i], cmap="Greys", vmin=0, vmax=16)
        axes[i].set_title(f"Chiffre : {y[i]}", fontweight="bold")
        axes[i].axis("off")

    for ax in axes[n_exemples:]:
        ax.axis("off")

    plt.suptitle("Exemples de chiffres manuscrits (jeu digits)", fontweight="bold")
    plt.tight_layout(h_pad=2.0)
    plt.savefig("t2_proj14_digits_exemples.png", dpi=300, bbox_inches="tight")
    plt.show()

def preparer_donnees(
    X: np.ndarray,
    y: np.ndarray,
    test_size: float = 0.2,
    random_state: int = 0,
) -> tuple[
    np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray, StandardScaler
]:
    """
    Découpe les données en ensembles apprentissage/test et applique
    une mise à l'échelle standard (centrage-réduction) sur les caractéristiques.
    """
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=test_size,
        stratify=y,
        random_state=random_state,
    )

    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    return X_train_scaled, X_test_scaled, X_test, y_train, y_test, scaler

def entrainer_classifieurs(
    X_train: np.ndarray,
    y_train: np.ndarray,
) -> tuple[LogisticRegression, MLPClassifier]:
    """
    Entraîne :
        - une régression logistique multinomiale (référence linéaire) ;
        - un perceptron multicouche (MLP).
    Renvoie les deux modèles ajustés.
    """
    # Régression logistique multinomiale
    clf_logreg = LogisticRegression(
        solver="lbfgs",
        max_iter=1000,
        random_state=0,
    )
    clf_logreg.fit(X_train, y_train)

    # Perceptron multicouche (MLP) relativement simple
    clf_mlp = MLPClassifier(
        hidden_layer_sizes=(64, 32),
        activation="relu",
        solver="adam",
        max_iter=1000,
        random_state=0,
    )
    clf_mlp.fit(X_train, y_train)

    return clf_logreg, clf_mlp

def evaluer_et_afficher(clf_logreg: LogisticRegression, clf_mlp: MLPClassifier, X_test: np.ndarray, y_test: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """
    Évalue les deux classifieurs sur le jeu de test, affiche les rapports
    de classification et trace la matrice de confusion du MLP.
    Renvoie :
        - y_pred_logreg : prédictions de la régression logistique ;
        - y_pred_mlp    : prédictions du MLP ;
        - cm_mlp        : matrice de confusion du MLP.
    """
    y_pred_logreg = clf_logreg.predict(X_test)
    y_pred_mlp = clf_mlp.predict(X_test)
    print('=== Régression logistique (référence linéaire) ===')
    print(classification_report(y_test, y_pred_logreg, digits=3))
    print('=== Perceptron multicouche (MLP) ===')
    print(classification_report(y_test, y_pred_mlp, digits=3))
    cm_mlp = confusion_matrix(y_test, y_pred_mlp)
    print(cm_mlp)
    fig, ax = plt.subplots(figsize=(5, 5))
    disp = ConfusionMatrixDisplay(confusion_matrix=cm_mlp)
    disp.plot(ax=ax, cmap='Greys')
    ax.set_xlabel('Classe prédite', fontweight='bold')
    ax.set_ylabel('Classe réelle', fontweight='bold')
    ax.set_title('Matrice de confusion - MLP', fontweight='bold')
    plt.tight_layout()
    plt.savefig('t2_proj14_digits_confusion.png', dpi=300, bbox_inches='tight')
    plt.show()
    return (y_pred_logreg, y_pred_mlp, cm_mlp)

def afficher_erreurs(
    X_test_original: np.ndarray,
    y_test: np.ndarray,
    y_pred: np.ndarray,
    max_images: int = 12,
) -> None:
    """
    Affiche quelques exemples de chiffres mal classés par le MLP.
    Les images sont reconstruites à partir des vecteurs de taille 64.
    """
    if type(max_images) is not int or max_images < 1:
        raise ValueError("max_images doit être un entier strictement positif.")
    erreurs = np.where(y_test != y_pred)[0]
    if erreurs.size == 0:
        print("Aucune erreur de classification sur le jeu de test (cas idéal).")
        return

    n_afficher = min(max_images, erreurs.size)
    indices = erreurs[:n_afficher]

    images_err = X_test_original[indices].reshape(-1, 8, 8)

    ncols = 4
    nrows = int(np.ceil(n_afficher / ncols))

    fig, axes = plt.subplots(nrows, ncols, figsize=(2.2 * ncols, 2.5 * nrows))
    axes = np.atleast_1d(axes).ravel()

    for ax, idx, img in zip(axes, indices, images_err):
        vrai = y_test[idx]
        predit = y_pred[idx]
        ax.imshow(img, cmap="Greys", vmin=0, vmax=16)
        ax.set_title(f"vrai : {vrai}, prédit : {predit}", fontweight="bold")
        ax.axis("off")

    # Masque les axes inutilisés
    for ax in axes[n_afficher:]:
        ax.axis("off")

    plt.suptitle("Exemples de chiffres mal classés (MLP)", fontweight="bold")
    plt.tight_layout()
    plt.savefig("t2_proj14_digits_erreurs.png", dpi=300, bbox_inches="tight")
    plt.show()

def main() -> None:
    # Chargement du jeu de données
    plt.style.use("grayscale")
    plt.rcParams.update({"font.size": 12})
    images, X, y = charger_digits()

    # Visualisation de quelques exemples bruts
    afficher_exemples(images, y, n_exemples=10)

    # Préparation des données (split + mise à l'échelle)
    X_train, X_test, X_test_original, y_train, y_test, scaler = preparer_donnees(
        X,
        y,
        test_size=0.2,
        random_state=0,
    )

    # Entraînement des classifieurs
    clf_logreg, clf_mlp = entrainer_classifieurs(X_train, y_train)

    # Évaluation, rapports et matrice de confusion
    y_pred_logreg, y_pred_mlp, cm_mlp = evaluer_et_afficher(
        clf_logreg,
        clf_mlp,
        X_test,
        y_test,
    )

    # Visualisation de quelques erreurs de classification du MLP
    afficher_erreurs(X_test_original, y_test, y_pred_mlp, max_images=12)

if __name__ == "__main__":
    main()
