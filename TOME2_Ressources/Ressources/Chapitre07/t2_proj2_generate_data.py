"""
Projet 2 : Génération d'un jeu de séries temporelles multi-capteurs.

Ce script simule des mesures issues de plusieurs capteurs sur un même système :
    - trois signaux oscillatoires de fréquences proches ;
    - des amplitudes et niveaux de bruit différents ;
    - une légère dérive possible sur l'un des capteurs.

Les données sont enregistrées dans le fichier 'mesures_multicapteurs.csv'
pour être ensuite exploitées dans un script d'analyse et de visualisation.
"""

import numpy as np
import pandas as pd

def generer_series_multicapteurs(
    n_points: int = 3000,
    dt: float = 0.01,
    graine: int = 2024,
) -> pd.DataFrame:
    """
    Génère un DataFrame contenant :
        - temps
        - capteur_1, capteur_2, capteur_3
    correspondant à trois séries temporelles associées au même scénario.
    """
    if type(n_points) is not int or n_points < 2:
        raise ValueError("n_points doit être un entier au moins égal à 2.")
    if not np.isfinite(dt) or dt <= 0:
        raise ValueError("dt doit être fini et strictement positif.")
    rng = np.random.default_rng(seed=graine)
    # Axe temporel régulier
    temps = np.arange(n_points) * dt

    # Paramètres de base des signaux (fréquences proches)
    freq1 = 1.0   # Hz
    freq2 = 1.2   # Hz
    freq3 = 0.8   # Hz
    omega1 = 2.0 * np.pi * freq1
    omega2 = 2.0 * np.pi * freq2
    omega3 = 2.0 * np.pi * freq3
    # Signal "principal" capteur_1 : oscillation + bruit
    signal1 = np.sin(omega1 * temps)
    bruit1 = rng.normal(loc=0.0, scale=0.15, size=n_points)
    capteur_1 = signal1 + bruit1

    # capteur_2 : oscillation de fréquence voisine, phase décalée, bruit différent
    signal2 = 0.8 * np.sin(omega2 * temps + 0.4)
    bruit2 = rng.normal(loc=0.0, scale=0.10, size=n_points)
    capteur_2 = signal2 + bruit2

    # capteur_3 : oscillation plus lente + légère dérive linéaire + bruit
    signal3 = 0.6 * np.sin(omega3 * temps - 0.2)
    derive = 0.01 * temps  # dérive lente, visible sur la durée de l'essai
    bruit3 = rng.normal(loc=0.0, scale=0.20, size=n_points)
    capteur_3 = signal3 + derive + bruit3
    df = pd.DataFrame(
        {
            "temps": temps,
            "capteur_1": capteur_1,
            "capteur_2": capteur_2,
            "capteur_3": capteur_3,
        }
    )
    return df

def main() -> None:
    """
    Point d'entrée principal : génération du jeu de séries multi-capteurs
    et sauvegarde dans un fichier CSV.
    """
    df = generer_series_multicapteurs(n_points=3000, dt=0.01, graine=2024)
    nom_fichier = "mesures_multicapteurs.csv"
    df.to_csv(nom_fichier, index=False)
    print(f"Fichier '{nom_fichier}' généré avec {len(df)} lignes.")

if __name__ == "__main__":
    main()
