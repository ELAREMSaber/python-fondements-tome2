"""
Projet 11 : Génération d'un jeu de données tabulaires synthétiques
pour un problème de classification supervisée.

Les données sont enregistrées dans :
    - 'donnees_tabulaires_synthetiques.csv'

Colonnes :
    - x1, x2, ..., x_d : variables explicatives numériques ;
    - classe : étiquette de classe (0 ou 1, ici binaire).
"""

import pandas as pd
from sklearn.datasets import make_classification


def generer_donnees_tabulaire(
    n_echantillons: int = 500,
    n_features: int = 4,
    graine: int = 0,
) -> pd.DataFrame:
    """
    Génère un DataFrame avec des colonnes 'x1', ..., 'x_d' et 'classe'.
    """
    X, y = make_classification(
        n_samples=n_echantillons,
        n_features=n_features,
        n_informative=2,
        n_redundant=0,
        n_repeated=0,
        n_classes=2,
        n_clusters_per_class=1,
        class_sep=1.5,
        flip_y=0.05,
        random_state=graine,
    )

    colonnes = {f"x{i+1}": X[:, i] for i in range(n_features)}
    colonnes["classe"] = y

    df = pd.DataFrame(colonnes)
    return df


def main() -> None:
    df = generer_donnees_tabulaire(
        n_echantillons=500,
        n_features=4,
        graine=0,
    )
    nom_fichier = "donnees_tabulaires_synthetiques.csv"
    df.to_csv(nom_fichier, index=False)
    print(f"Fichier '{nom_fichier}' généré avec {len(df)} lignes.")


if __name__ == "__main__":
    main()
