"""
Projet 1 : Génération d'un jeu de données scientifiques synthétiques.

Ce script génère un jeu de données inspiré d'un essai mécanique simple :
    - un signal de type oscillation amortie (par ex. déplacement) ;
    - une grandeur associée construite à partir du déplacement et de sa dérivée ;
    - du bruit de mesure ;
    - quelques valeurs manquantes ;
    - quelques points aberrants (outliers).

Les données sont enregistrées dans le fichier 'mesures_scientifiques.csv',
qui pourra ensuite être analyse par le script d'analyse exploratoire.
"""

import numpy as np
import pandas as pd


def generer_donnees(
    n_points: int = 1500,
    dt: float = 0.01,
    graine: int = 123,
) -> pd.DataFrame:
    """
    Génère un DataFrame contenant les colonnes :
        - temps
        - mesure_1 : oscillation amortie + bruit
        - mesure_2 : force linéaire en déplacement et vitesse, avec bruit.
    """
    if type(n_points) is not int or n_points < 2:
        raise ValueError("n_points doit être un entier au moins égal à 2.")
    if not np.isfinite(dt) or dt <= 0:
        raise ValueError("dt doit être fini et strictement positif.")
    rng = np.random.default_rng(seed=graine)

    # Axe temporel régulier
    temps = np.arange(n_points) * dt

    # Paramètres d'une oscillation amortie
    frequence = 2.0           # Hz
    taux_amortissement = 0.05  # taux d'amortissement exponentiel [s^-1]
    omega = 2.0 * np.pi * frequence

    # Déplacement idéal (oscillation amortie)
    deplacement_ideal = np.exp(-taux_amortissement * temps) * np.sin(omega * temps)

    # Bruit de mesure sur le déplacement
    bruit_deplacement = rng.normal(loc=0.0, scale=0.02, size=n_points)
    mesure_1 = deplacement_ideal + bruit_deplacement

    # Approximation de la vitesse ; la dérivation amplifie le bruit.
    vitesse = np.gradient(mesure_1, dt)

    # Paramètres "mécaniques" fictifs
    raideur = 10.0            # N / unite_deplacement
    amortissement = 0.5       # N.s / unite_deplacement

    # Force construite à partir du déplacement déjà bruité
    force_modele = raideur * mesure_1 + amortissement * vitesse

    # Bruit de mesure sur la force
    bruit_force = rng.normal(loc=0.0, scale=0.1, size=n_points)
    mesure_2 = force_modele + bruit_force

    # Construction du DataFrame
    df = pd.DataFrame(
        {
            "temps": temps,
            "mesure_1": mesure_1,
            "mesure_2": mesure_2,
        }
    )

    return df


def introduire_valeurs_manquantes(
    df: pd.DataFrame, proportion: float = 0.01
) -> pd.DataFrame:
    """
    Introduit des valeurs manquantes dans le DataFrame en remplaçant
    une petite proportion de lignes par NaN pour certaines colonnes.
    """
    if not 0 <= proportion <= 1:
        raise ValueError("proportion doit appartenir à [0, 1].")
    df_modifie = df.copy()
    n_lignes = len(df_modifie)
    n_manquantes = int(proportion * n_lignes)

    rng = np.random.default_rng(seed=456)
    indices = rng.choice(n_lignes, size=n_manquantes, replace=False)

    # Ici, on introduit des NaN sur mesure_1 et mesure_2
    colonnes = [df_modifie.columns.get_loc(nom)
                for nom in ["mesure_1", "mesure_2"]]
    df_modifie.iloc[indices, colonnes] = np.nan

    return df_modifie


def introduire_outliers(df: pd.DataFrame, proportion: float = 0.005) -> pd.DataFrame:
    """
    Introduit quelques points aberrants (outliers) en ajoutant une valeur
    très élevée (ou très faible) à certaines mesures.
    """
    if not 0 <= proportion <= 1:
        raise ValueError("proportion doit appartenir à [0, 1].")
    df_modifie = df.copy()
    n_lignes = len(df_modifie)
    n_outliers = int(proportion * n_lignes)

    rng = np.random.default_rng(seed=789)
    indices = rng.choice(n_lignes, size=n_outliers, replace=False)

    # Ajout d'une perturbation importante sur la force
    colonne = df_modifie.columns.get_loc("mesure_2")
    df_modifie.iloc[indices, colonne] += rng.choice(
        [5.0, -5.0], size=n_outliers
    )

    return df_modifie


def main() -> None:
    """
    Point d'entrée principal : génération du jeu de données,
    introduction de valeurs manquantes et d'outliers, puis sauvegarde en CSV.
    """
    df = generer_donnees(n_points=1500, dt=0.01, graine=123)
    df = introduire_valeurs_manquantes(df, proportion=0.01)
    df = introduire_outliers(df, proportion=0.005)

    nom_fichier = "mesures_scientifiques.csv"
    df.to_csv(nom_fichier, index=False)

    print(f"Fichier '{nom_fichier}' généré avec {len(df)} lignes.")


if __name__ == "__main__":
    main()
