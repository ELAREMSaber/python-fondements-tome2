"""
Projet 1 : Analyse exploratoire d'un jeu de données scientifiques.

Ce script charge un fichier CSV contenant des données scientifiques synthétiques
('mesures_scientifiques.csv' généré par t2_proj1_generate_data.py),
produit quelques statistiques descriptives et génère des graphiques
simples pour visualiser les données.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


def charger_donnees(chemin_fichier: str) -> pd.DataFrame:
    """
    Charge le fichier CSV dans un DataFrame pandas et effectue
    une vérification minimale des colonnes attendues.
    """
    df = pd.read_csv(chemin_fichier)

    colonnes_attendues = {"temps", "mesure_1", "mesure_2"}
    manquantes = colonnes_attendues - set(df.columns)
    if manquantes:
        raise ValueError(
            f"Colonnes manquantes dans le fichier : {', '.join(sorted(manquantes))}"
        )

    for nom in colonnes_attendues:
        df[nom] = pd.to_numeric(df[nom], errors="raise")
    if not np.isfinite(df["temps"]).all() or np.isinf(
        df[["mesure_1", "mesure_2"]].to_numpy()
    ).any():
        raise ValueError("Temps non finis ou mesures infinies.")
    if not df["temps"].diff().iloc[1:].gt(0).all():
        raise ValueError("Les temps doivent être strictement croissants.")
    return df


def nettoyer_donnees(df: pd.DataFrame) -> pd.DataFrame:
    """
    Gère les valeurs manquantes et, de manière simple, élimine les lignes
    où les mesures sont manquantes. D'autres stratégies (imputation) sont
    possibles en fonction du contexte d'analyse.
    """
    # Comptage des valeurs manquantes par colonne
    print("Nombre de valeurs manquantes par colonne :")
    print(df.isna().sum())
    print()

    # Suppression des lignes comportant au moins une valeur manquante
    df_nettoye = df.dropna(subset=["temps", "mesure_1", "mesure_2"]).copy()
    if df_nettoye.empty:
        raise ValueError("Aucune mesure complète à analyser.")

    print(f"Nombre de lignes avant nettoyage : {len(df)}")
    print(f"Nombre de lignes après nettoyage : {len(df_nettoye)}")
    print()

    return df_nettoye


def statistiques_descriptives(df: pd.DataFrame) -> None:
    """
    Affiche un résumé statistique des colonnes numériques
    (moyenne, écart-type, quantiles, etc.).
    """
    print("Statistiques descriptives des colonnes numériques :")
    print(df.describe())
    print()


def tracer_histogrammes(df: pd.DataFrame) -> None:
    """
    Trace les histogrammes des principales grandeurs synthétiques.
    """
    colonnes_mesures = ["mesure_1", "mesure_2"]

    axes = df[colonnes_mesures].hist(bins=30, figsize=(8, 4))
    for ax, libelle in zip(axes.ravel(), ["Déplacement [u]", "Force [N]"]):
        ax.set_xlabel(libelle)
        ax.set_ylabel("Effectif")
    plt.suptitle("Histogrammes des grandeurs synthétiques")
    plt.tight_layout()
    plt.savefig("t2_proj1_histogrammes.png", dpi=300, bbox_inches="tight")
    plt.show()


def tracer_mesures_temps(df: pd.DataFrame) -> None:
    """Trace chaque grandeur sur son propre axe vertical."""
    fig, axes = plt.subplots(2, 1, sharex=True, figsize=(8, 5))
    for ax, colonne, style in zip(axes, ["mesure_1", "mesure_2"], ["-", "--"]):
        ax.plot(df["temps"], df[colonne], linestyle=style, linewidth=1.1)
        unites = {"mesure_1": "Déplacement [u]", "mesure_2": "Force [N]"}
        ax.set_ylabel(unites[colonne])
        ax.grid(True)
    axes[0].set_title("Évolution temporelle des mesures")
    axes[-1].set_xlabel("Temps [s]")
    plt.tight_layout()
    plt.savefig("t2_proj1_series_temps.png", dpi=300, bbox_inches="tight")
    plt.show()


def tracer_relation(df: pd.DataFrame) -> None:
    """
    Visualise la relation entre les deux grandeurs et calcule leur
    coefficient de corrélation linéaire de Pearson.
    """
    mesures = df[["mesure_1", "mesure_2"]]
    if len(mesures) < 2 or (mesures.nunique() < 2).any():
        raise ValueError("La corrélation exige deux séries non constantes.")
    coefficient = mesures.corr().iloc[0, 1]
    print(f"Corrélation linéaire mesure_1 / mesure_2 : {coefficient:.3f}")

    plt.figure(figsize=(5, 5))
    plt.scatter(df["mesure_1"], df["mesure_2"], alpha=0.6)
    plt.xlabel("Déplacement [u]")
    plt.ylabel("Force [N]")
    plt.title(f"Relation entre les mesures (r = {coefficient:.3f})")
    plt.grid(True)
    plt.tight_layout()
    plt.savefig("t2_proj1_correlation.png", dpi=300, bbox_inches="tight")
    plt.show()


def main() -> None:
    """
    Point d'entrée principal du script : charge les données, les nettoie,
    affiche des statistiques descriptives et génère quelques graphiques.
    """
    plt.style.use("grayscale")
    plt.rcParams.update({"font.size": 12})
    chemin = "mesures_scientifiques.csv"

    # Chargement des données
    df = charger_donnees(chemin)

    # Inspection rapide de la structure du DataFrame
    print("Aperçu des premières lignes du jeu de données :")
    print(df.head())
    print()
    print("Informations générales sur le DataFrame :")
    df.info()
    print()

    # Nettoyage simple des données
    df_nettoye = nettoyer_donnees(df)

    # Statistiques descriptives
    statistiques_descriptives(df_nettoye)

    # Visualisations
    tracer_histogrammes(df_nettoye)
    tracer_mesures_temps(df_nettoye)
    tracer_relation(df_nettoye)


if __name__ == "__main__":
    main()
