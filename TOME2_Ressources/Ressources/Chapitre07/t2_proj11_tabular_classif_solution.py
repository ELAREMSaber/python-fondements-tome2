"""
Projet 11 : Classification supervisée sur données tabulaires.

Ce script :
    - charge 'donnees_tabulaires_synthetiques.csv' ;
    - sépare les variables explicatives X et la cible y ;
    - réalise un découpage apprentissage/test ;
    - applique une standardisation des variables explicatives ;
    - entraîne trois classifieurs :
        * k plus proches voisins (k-NN) ;
        * régression logistique ;
        * arbre de décision ;
    - évalue les performances (accuracy) ;
    - affiche les matrices de confusion pour chaque modèle.
"""

from sklearn.metrics import confusion_matrix
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.metrics import (
    ConfusionMatrixDisplay,
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
)
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.preprocessing import StandardScaler


def charger_donnees(chemin: str) -> pd.DataFrame:
    """Charge le fichier CSV dans un DataFrame pandas."""
    df = pd.read_csv(chemin)
    return df


def preparer_variables_et_cible(df: pd.DataFrame):
    """
    Sépare les variables explicatives X (colonnes x1, x2, ...)
    et la variable cible y (colonne 'classe').
    """
    colonnes_features = [c for c in df.columns if c.startswith("x")]
    if not colonnes_features or "classe" not in df.columns:
        raise ValueError(
            "Des colonnes explicatives x... et la cible classe sont requises."
        )
    X = df[colonnes_features].apply(pd.to_numeric, errors="raise").to_numpy()
    y = pd.to_numeric(df["classe"], errors="raise").to_numpy()
    if not np.isfinite(X).all() or not np.array_equal(np.unique(y), [0, 1]):
        raise ValueError("Variables finies et deux classes 0 et 1 requises.")
    if np.bincount(y.astype(int)).min() < 2:
        raise ValueError("Au moins deux observations par classe sont requises.")
    return X, y


def decoupage_apprentissage_test(
    X: np.ndarray,
    y: np.ndarray,
    test_size: float = 0.3,
    random_state: int = 0,
):
    """
    Découpe les données en ensembles d'apprentissage et de test.
    """
    X_train, X_test, y_train, y_test = train_test_split(
        X, y,
        test_size=test_size,
        random_state=random_state,
        stratify=y,
    )
    return X_train, X_test, y_train, y_test


def standardiser_donnees(
    X_train: np.ndarray,
    X_test: np.ndarray,
):
    """
    Applique une standardisation (centrage-réduction) sur les variables
    explicatives, en ajustant le scaler sur l'ensemble d'apprentissage.
    """
    scaler = StandardScaler()
    X_train_std = scaler.fit_transform(X_train)
    X_test_std = scaler.transform(X_test)
    return X_train_std, X_test_std, scaler


def entrainer_et_evaluer_classifieurs(X_train: np.ndarray, y_train: np.ndarray, X_test: np.ndarray, y_test: np.ndarray) -> None:
    """
    Entraîne plusieurs classifieurs et affiche leurs performances
    ainsi que les matrices de confusion correspondantes.
    """
    if len(X_train) < 5:
        raise ValueError('k-NN avec k=5 exige au moins cinq observations.')
    classifieurs = {'k-NN (k=5)': KNeighborsClassifier(n_neighbors=5), 'Régression logistique': LogisticRegression(max_iter=1000), 'Arbre de décision': DecisionTreeClassifier(max_depth=5, random_state=0)}
    resultats = {}
    for nom, clf in classifieurs.items():
        clf.fit(X_train, y_train)
        y_pred = clf.predict(X_test)
        acc = accuracy_score(y_test, y_pred)
        precision = precision_score(y_test, y_pred, zero_division=0)
        rappel = recall_score(y_test, y_pred, zero_division=0)
        f1 = f1_score(y_test, y_pred, zero_division=0)
        resultats[nom] = (acc, precision, rappel, f1, y_pred)
    print("=== Performances sur l'ensemble de test ===")
    for nom, (acc, precision, rappel, f1, y_pred) in resultats.items():
        print(f'{nom:25s} : accuracy={acc:.3f}, précision={precision:.3f}, rappel={rappel:.3f}, F1={f1:.3f}')
        print(confusion_matrix(y_test, y_pred, labels=[0, 1]))
    print()
    for nom, (acc, precision, rappel, f1, y_pred) in resultats.items():
        fig, ax = plt.subplots(figsize=(4, 4))
        disp = ConfusionMatrixDisplay.from_predictions(y_test, y_pred, labels=[0, 1], display_labels=['classe 0', 'classe 1'], cmap='Greys', colorbar=False, ax=ax)
        ax.set_title(f'Matrice de confusion\n{nom}', fontweight='bold')
        ax.set_xlabel('Classe prédite', fontweight='bold')
        ax.set_ylabel('Classe réelle', fontweight='bold')
        ax.xaxis.label.set_fontweight('bold')
        ax.yaxis.label.set_fontweight('bold')
        plt.tight_layout()
        nom_normalise = {
            'k-NN (k=5)': 'knn_k=5',
            'Régression logistique': 'regression_logistique',
            'Arbre de décision': 'arbre_de_decision',
        }[nom]
        nom_fichier = f't2_proj11_confusion_{nom_normalise}.png'
        plt.savefig(nom_fichier, dpi=300, bbox_inches='tight')
        if nom == 'Régression logistique':
            plt.savefig('t2_proj11_confusion_logreg.png', dpi=300, bbox_inches='tight')
        plt.show()


def main() -> None:
    plt.style.use("grayscale")
    plt.rcParams.update({"font.size": 12})
    chemin = "donnees_tabulaires_synthetiques.csv"
    df = charger_donnees(chemin)

    X, y = preparer_variables_et_cible(df)
    X_train, X_test, y_train, y_test = decoupage_apprentissage_test(
        X, y, test_size=0.3, random_state=0
    )

    X_train_std, X_test_std, _ = standardiser_donnees(X_train, X_test)

    entrainer_et_evaluer_classifieurs(X_train_std, y_train, X_test_std, y_test)


if __name__ == "__main__":
    main()
