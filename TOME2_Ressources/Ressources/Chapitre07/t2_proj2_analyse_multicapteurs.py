"""
Projet 2 : Visualisation de séries temporelles multi-capteurs.

Ce script charge le fichier 'mesures_multicapteurs.csv' généré par
t2_proj2_generate_data.py, vérifie sa structure, calcule quelques statistiques
descriptives et produit plusieurs graphiques pour comparer les signaux
de trois capteurs sur un même axe temporel.
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def charger_donnees(chemin_fichier: str) -> pd.DataFrame:
    """
    Charge le fichier CSV dans un DataFrame pandas et vérifie
    la présence des colonnes attendues.
    """
    df = pd.read_csv(chemin_fichier)

    colonnes_attendues = {"temps", "capteur_1", "capteur_2", "capteur_3"}
    manquantes = colonnes_attendues - set(df.columns)
    if manquantes:
        raise ValueError(
            f"Colonnes manquantes dans le fichier : {', '.join(sorted(manquantes))}"
        )

    for nom in colonnes_attendues:
        df[nom] = pd.to_numeric(df[nom], errors="raise")
    if len(df) < 2 or not np.isfinite(df[list(colonnes_attendues)]).all().all():
        raise ValueError("Au moins deux lignes de valeurs finies sont requises.")
    pas = np.diff(df["temps"].to_numpy())
    if (not np.isfinite(pas).all() or np.any(pas <= 0)
            or not np.allclose(pas, pas[0], rtol=1e-7, atol=0)):
        raise ValueError("Les temps doivent être croissants et réguliers.")
    return df

def statistiques_descriptives(df: pd.DataFrame) -> None:
    """
    Affiche un résumé statistique des mesures de chaque capteur.
    """
    print("Statistiques descriptives des capteurs :")
    print(df[["capteur_1", "capteur_2", "capteur_3"]].describe())
    print()

def _legende_en_gras(ax) -> None:
    """
    Met en gras tous les textes de la légende de l'axe donné.
    """
    leg = ax.get_legend()
    if leg is not None:
        for txt in leg.get_texts():
            txt.set_fontweight("bold")

def tracer_signaux_bruts(df: pd.DataFrame) -> None:
    """Sépare les capteurs en conservant les mêmes échelles d'axes."""
    fig, axes = plt.subplots(3, 1, sharex=True, sharey=True, figsize=(9, 6))
    colonnes = ["capteur_1", "capteur_2", "capteur_3"]
    for ax, col, style, marqueur in zip(
        axes, colonnes, ["-", "--", "-."], ["o", "s", "^"]
    ):
        ax.plot(df["temps"], df[col], linewidth=1.1, linestyle=style,
                marker=marqueur, markersize=2.5, markevery=60)
        ax.set_ylabel(col, fontweight="bold")
        ax.grid(True)
    axes[0].set_title("Signaux bruts (unités arbitraires)", fontweight="bold")
    axes[-1].set_xlabel("Temps [s]", fontweight="bold")
    plt.tight_layout()
    plt.savefig("t2_proj2_signaux_bruts.png", dpi=300, bbox_inches="tight")
    plt.show()

def ajouter_moyennes_glissantes(df: pd.DataFrame, fenetre: int = 25) -> pd.DataFrame:
    """
    Ajoute, pour chaque capteur, une moyenne glissante sur 'fenetre' points
    dans de nouvelles colonnes.
    """
    if type(fenetre) is not int or not 1 <= fenetre <= len(df):
        raise ValueError("La fenêtre doit contenir de 1 à len(df) points.")
    df_smooth = df.copy()

    for col in ["capteur_1", "capteur_2", "capteur_3"]:
        nom_col_smooth = f"{col}_smooth"
        df_smooth[nom_col_smooth] = (
            df_smooth[col].rolling(window=fenetre, center=True).mean()
        )

    return df_smooth

def tracer_signaux_lisses(df_smooth: pd.DataFrame) -> None:
    """
    Trace, pour le capteur_1, le signal brut et sa moyenne glissante, puis
    représente les moyennes glissantes des trois capteurs sur des axes
    séparés de mêmes échelles. Les styles restent distincts en noir et blanc.
    """
    # Exemple détaillé sur capteur_1
    fig1, ax1 = plt.subplots(figsize=(9, 4))
    ax1.plot(
        df_smooth["temps"],
        df_smooth["capteur_1"],
        label="capteur_1 (brut)",
        linewidth=0.8,
        linestyle="-",
    )
    ax1.plot(
        df_smooth["temps"],
        df_smooth["capteur_1_smooth"],
        label="capteur_1 (moyenne glissante)",
        linewidth=2.0,
        linestyle="--",
    )

    ax1.set_xlabel("Temps [s]", fontweight="bold")
    ax1.set_ylabel("Amplitude", fontweight="bold")
    ax1.set_title(
        "Capteur 1 : signal brut et moyenne glissante",
        fontweight="bold",
    )
    ax1.grid(True)
    ax1.legend()
    _legende_en_gras(ax1)

    plt.tight_layout()
    plt.savefig("t2_proj2_capteur1_smooth.png", dpi=300, bbox_inches="tight")
    plt.show()

    # Comparaison sur des axes séparés de mêmes échelles.
    fig2, axes = plt.subplots(3, 1, sharex=True, sharey=True, figsize=(9, 6))
    colonnes = ["capteur_1", "capteur_2", "capteur_3"]
    for ax, col, style in zip(axes, colonnes, ["-", "--", "-."]):
        ax.plot(df_smooth["temps"], df_smooth[f"{col}_smooth"],
                linewidth=1.5, linestyle=style)
        ax.set_ylabel(col, fontweight="bold")
        ax.grid(True)
    axes[0].set_title("Moyennes glissantes (unités arbitraires)", fontweight="bold")
    axes[-1].set_xlabel("Temps [s]", fontweight="bold")
    plt.tight_layout()
    plt.savefig("t2_proj2_multicapteurs_smooth.png", dpi=300, bbox_inches="tight")
    plt.show()

def main() -> None:
    """
    Point d'entrée principal : chargement des données, inspection,
    calcul de moyennes glissantes et génération des graphiques.
    """
    plt.style.use("grayscale")
    plt.rcParams.update({"font.size": 12})
    chemin = "mesures_multicapteurs.csv"

    df = charger_donnees(chemin)

    print("Aperçu des premières lignes du jeu de données :")
    print(df.head())
    print()

    statistiques_descriptives(df)

    # Signaux bruts
    tracer_signaux_bruts(df)

    # Ajout de moyennes glissantes
    df_smooth = ajouter_moyennes_glissantes(df, fenetre=25)

    # Visualisation des signaux lissés
    tracer_signaux_lisses(df_smooth)

if __name__ == "__main__":
    main()
