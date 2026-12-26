"""
Projet 10 : Génération d'une série temporelle simple pour la prédiction.

Ce script génère une série synthétique de températures quotidiennes
sur plusieurs années, avec :
    - composante saisonnière annuelle (variation sinusoïdale) ;
    - tendance linéaire lente ;
    - bruit de mesure gaussien.

Les données sont enregistrées dans 'serie_temperature_synthetique.csv'
sous la forme :
    - date : date calendaire (YYYY-MM-DD) ;
    - temperature_C : température synthétique en degrés Celsius.
"""

import numpy as np
import pandas as pd


def generer_serie_temperature(
    n_jours: int = 1000,
    date_depart: str = "2000-01-01",
    graine: int = 123,
) -> pd.DataFrame:
    """
    Génère un DataFrame avec une colonne 'date' et une colonne 'temperature_C'.
    """
    if type(n_jours) is not int or n_jours < 1:
        raise ValueError("n_jours doit être un entier strictement positif.")
    rng = np.random.default_rng(seed=graine)

    # Échelle temporelle discrète (jours)
    dates = pd.date_range(start=date_depart, periods=n_jours, freq="D")
    t = np.arange(n_jours)

    # Composante saisonnière (période ~ 365 jours)
    periode = 365.0
    saison = 10.0 * np.sin(2.0 * np.pi * t / periode)

    # Tendance linéaire lente
    tendance = 0.002 * t  # léger réchauffement

    # Niveau moyen
    base = 15.0  # degrés C

    # Bruit gaussien
    bruit = rng.normal(loc=0.0, scale=1.5, size=n_jours)

    temperature = base + saison + tendance + bruit

    df = pd.DataFrame(
        {
            "date": dates,
            "temperature_C": temperature,
        }
    )
    return df


def main() -> None:
    df = generer_serie_temperature(
        n_jours=1000, date_depart="2000-01-01", graine=123
    )
    nom_fichier = "serie_temperature_synthetique.csv"
    df.to_csv(nom_fichier, index=False)
    print(f"Fichier '{nom_fichier}' généré avec {len(df)} lignes.")


if __name__ == "__main__":
    main()
