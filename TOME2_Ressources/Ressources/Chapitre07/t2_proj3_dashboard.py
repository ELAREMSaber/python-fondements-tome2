"""
Projet 3 : Tableau de bord simple pour un jeu de données expérimentales.

Ce script construit un "tableau de bord" minimal à partir d'un fichier CSV :
    - résumé statistique global ;
    - histogrammes des colonnes numériques ;
    - figure(s) de séries temporelles si une colonne 'temps' est présente ;
    - nuage(s) de points pour quelques paires de variables ;
    - rapport texte synthétique.

Les figures sont enregistrées au format PNG et les textes imprimés
dans la console ainsi que, de manière optionnelle, dans un fichier .txt.
"""

import pathlib

import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator
import numpy as np
import pandas as pd

def charger_donnees(chemin_fichier: str) -> pd.DataFrame:
    """
    Charge le fichier CSV dans un DataFrame pandas.
    """
    df = pd.read_csv(chemin_fichier)
    if df.empty:
        raise ValueError("Le fichier ne contient aucune ligne de données.")
    nombres = df.select_dtypes(include="number")
    if np.isinf(nombres.to_numpy()).any():
        raise ValueError("Les colonnes numériques contiennent des valeurs infinies.")
    print(f"Fichier chargé : {chemin_fichier}")
    print(f"Nombre de lignes : {len(df)}")
    print(f"Colonnes : {list(df.columns)}")
    print()
    return df

def statistiques_descriptives(df: pd.DataFrame) -> pd.DataFrame:
    """
    Calcule et renvoie un résumé des colonnes numériques et catégorielles.
    """
    desc = df.describe(include="all")
    print("Résumé statistique global :")
    print(desc)
    print()
    return desc

def tracer_histogrammes(
    df: pd.DataFrame,
    colonnes_numeriques: list[str],
    nom_base: str,
) -> str | None:
    """
    Trace des histogrammes pour les colonnes numériques et sauvegarde la figure.
    Retourne le nom du fichier image généré.
    """
    if not colonnes_numeriques:
        print("Aucune colonne numérique pour les histogrammes.")
        return None

    n = len(colonnes_numeriques)
    ncols = min(2, n)
    nrows = int(np.ceil(n / ncols))

    fig, axes = plt.subplots(
        nrows=nrows, ncols=ncols, figsize=(4 * ncols, 3 * nrows)
    )
    axes = np.atleast_1d(axes).ravel()

    for ax, col in zip(axes, colonnes_numeriques):
        ax.hist(df[col].dropna(), bins=30, edgecolor="black", linewidth=0.8)
        ax.set_title(col, fontweight="bold")
        ax.xaxis.set_major_locator(MaxNLocator(nbins=4))
        ax.set_xlabel(col, fontweight="bold")
        ax.set_ylabel("Effectif", fontweight="bold")

    # Désactive les axes inutilisés
    for ax in axes[len(colonnes_numeriques):]:
        ax.axis("off")

    plt.tight_layout()

    nom_fichier = f"{nom_base}_histogrammes.png"
    plt.savefig(nom_fichier, dpi=300)
    plt.close(fig)

    print(f"Figure d'histogrammes enregistrée dans : {nom_fichier}")
    return nom_fichier

def tracer_series_si_temps(
    df: pd.DataFrame,
    nom_base: str,
    nom_col_temps: str | None = "temps",
) -> str | None:
    """
    Trace chaque grandeur numérique sur un axe distinct, partageant
    la même colonne temporelle.
    Styles choisis pour être lisibles en noir et blanc.
    """
    if nom_col_temps is None or nom_col_temps not in df.columns:
        print("Aucune colonne 'temps' détectée : pas de courbes temporelles.")
        return None

    colonnes_numeriques = df.select_dtypes(include="number").columns.tolist()
    colonnes_numeriques = [c for c in colonnes_numeriques if c != nom_col_temps]

    if not colonnes_numeriques:
        print("Aucune colonne numérique (hors 'temps') pour les séries temporelles.")
        return None

    t = pd.to_numeric(df[nom_col_temps], errors="raise").to_numpy()
    if not np.isfinite(t).all() or not np.all(np.diff(t) > 0):
        raise ValueError("Les temps doivent être finis et strictement croissants.")
    fig, axes = plt.subplots(
        len(colonnes_numeriques), 1, sharex=True,
        figsize=(7, 2.5 * len(colonnes_numeriques)), squeeze=False,
    )
    axes = axes.ravel()

    styles = ["-", "--", "-.", ":"]
    markers = ["o", "s", "^", "D"]

    for i, (ax, col) in enumerate(zip(axes, colonnes_numeriques)):
        style = styles[i % len(styles)]
        marker = markers[i % len(markers)]
        ax.plot(
            t,
            df[col].values,
            label=col,
            linestyle=style,
            marker=marker,
            markersize=2.0, markevery=max(1, len(df) // 40),
            linewidth=1.1,
        )

        ax.set_ylabel(col, fontweight="bold")
        ax.grid(True)
    axes[-1].set_xlabel(nom_col_temps, fontweight="bold")
    axes[0].set_title("Évolution des grandeurs", fontweight="bold")

    plt.tight_layout()

    nom_fichier = f"{nom_base}_series_temps.png"
    plt.savefig(nom_fichier, dpi=300)
    plt.close(fig)

    print(f"Figure de séries temporelles enregistrée dans : {nom_fichier}")
    return nom_fichier

def tracer_nuages_si_pairs(
    df: pd.DataFrame,
    colonnes_numeriques: list[str],
    nom_base: str,
    max_pairs: int = 2,
) -> str | None:
    """
    Trace quelques nuages de points pour illustrer les relations
    entre paires de variables numériques.
    """
    if type(max_pairs) is not int or max_pairs < 1:
        raise ValueError("max_pairs doit être un entier strictement positif.")
    if len(colonnes_numeriques) < 2:
        print("Pas assez de colonnes numériques pour tracer des nuages de points.")
        return None

    paires = []
    for i in range(len(colonnes_numeriques)):
        for j in range(i + 1, len(colonnes_numeriques)):
            paires.append((colonnes_numeriques[i], colonnes_numeriques[j]))
    paires = paires[:max_pairs]

    n = len(paires)
    fig, axes = plt.subplots(1, n, figsize=(5 * n, 4))
    axes = np.atleast_1d(axes)

    for ax, (col_x, col_y) in zip(axes, paires):
        ax.scatter(
            df[col_x].values,
            df[col_y].values,
            s=10,
            alpha=0.7,
        )
        ax.xaxis.set_major_locator(MaxNLocator(nbins=5))
        ax.set_xlabel(col_x, fontweight="bold")
        ax.set_ylabel(col_y, fontweight="bold")
        ax.set_title(f"{col_y}\nen fonction de {col_x}", fontweight="bold")
        ax.grid(True)

    plt.tight_layout()

    nom_fichier = f"{nom_base}_nuages_points.png"
    plt.savefig(nom_fichier, dpi=300)
    plt.close(fig)

    print(f"Figure de nuages de points enregistrée dans : {nom_fichier}")
    return nom_fichier

def generer_rapport_texte(
    desc: pd.DataFrame,
    chemin_rapport: str,
    nom_fichier_donnees: str,
) -> None:
    """
    Génère un rapport texte très simple à partir du DataFrame de
    statistiques descriptives.
    """
    with open(chemin_rapport, "w", encoding="utf-8") as f:
        f.write(f"Rapport d'analyse pour le fichier : {nom_fichier_donnees}\n")
        f.write("=" * 70 + "\n\n")
        f.write("Résumé statistique global (DataFrame.describe) :\n\n")
        f.write(desc.to_string())
        f.write("\n\n")
        f.write("Commentaires à compléter par l'utilisateur :\n")
        f.write("- Colonnes principales à surveiller ;\n")
        f.write("- Ordres de grandeur des valeurs ;\n")
        f.write("- Éventuelles valeurs extrêmes ou dispersions marquées.\n")

    print(f"Rapport texte enregistré dans : {chemin_rapport}")
    print()

def analyser_fichier(chemin_fichier: str) -> None:
    """
    Fonction principale de tableau de bord :
        - charge un fichier CSV ;
        - calcule un résumé statistique ;
        - génère des histogrammes ;
        - génère des séries temporelles si possible ;
        - génère quelques nuages de points ;
        - enregistre un rapport texte.
    """
    df = charger_donnees(chemin_fichier)

    # Statistiques descriptives
    desc = statistiques_descriptives(df)

    # Colonnes numériques (hors colonnes non pertinentes, si besoin)
    colonnes_numeriques = df.select_dtypes(include="number").columns.tolist()

    # Nom de base pour les fichiers images
    nom_path = pathlib.Path(chemin_fichier)
    nom_base = nom_path.stem  # par ex. 'traction_acier'

    # Histogrammes
    tracer_histogrammes(df, colonnes_numeriques, nom_base)

    # Séries temporelles si une colonne de temps existe
    if "temps" in df.columns:
        nom_col_temps = "temps"
    elif "temps_s" in df.columns:
        nom_col_temps = "temps_s"
    else:
        nom_col_temps = None
    tracer_series_si_temps(df, nom_base, nom_col_temps=nom_col_temps)

    # Quelques nuages de points. On évite la colonne temporelle quand
    # au moins deux autres variables numériques sont disponibles.
    colonnes_relation = [
        c for c in colonnes_numeriques if c not in {"temps", "temps_s"}
    ]
    if len(colonnes_relation) < 2:
        colonnes_relation = colonnes_numeriques
    tracer_nuages_si_pairs(df, colonnes_relation, nom_base, max_pairs=2)

    # Rapport texte
    nom_rapport = f"{nom_base}_rapport.txt"
    generer_rapport_texte(desc, nom_rapport, chemin_fichier)

def main() -> None:
    """
    Point d'entrée principal : appel de la fonction analyser_fichier
    sur un jeu de données exemple (à adapter selon le contexte).
    """
    plt.style.use("grayscale")
    plt.rcParams.update({"font.size": 12})
    chemin_exemple = "traction_acier.csv"
    analyser_fichier(chemin_exemple)

if __name__ == "__main__":
    main()
