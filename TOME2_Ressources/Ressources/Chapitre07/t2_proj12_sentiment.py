"""
Projet 12 : Analyse de sentiment sur textes courts.

Le script est volontairement autonome : il génère un petit corpus local,
le nettoie, vectorise les textes par TF-IDF, entraîne une régression
logistique et produit deux figures reproductibles.
"""

import re
from pathlib import Path

from sklearn.metrics import confusion_matrix
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    ConfusionMatrixDisplay,
    classification_report,
)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline

GRAINE = 42
CHEMIN_CORPUS = Path("sentiments_courts.csv")

# Mots fonctionnels simples. Les négations sont conservées volontairement.
MOTS_OUTILS = {
    "le", "la", "les", "un", "une", "des", "du", "de", "d", "ce",
    "cet", "cette", "ces", "et", "ou", "mais", "donc", "car", "a", "à", "au",
    "aux", "en", "dans", "pour", "par", "avec", "sur", "se", "sa", "son",
    "ses", "mon", "ma", "mes", "ton", "ta", "tes", "est", "sont", "être",
    "avoir", "je", "tu", "il", "elle", "nous", "vous", "ils", "elles",
}

def construire_donnees() -> list[tuple[str, int]]:
    """Construit un corpus local équilibré à partir de patrons simples."""
    noms = [
        "cours", "projet", "chapitre", "script", "programme", "modèle",
        "exemple", "graphique", "résultat", "exercice", "tableau", "traitement",
    ]
    positifs = [
        "clair", "utile", "précis", "robuste", "cohérent", "fiable",
        "lisible", "correct", "excellent", "efficace", "soigné", "pertinent",
    ]
    negatifs = [
        "confus", "inutile", "imprécis", "fragile", "incohérent", "douteux",
        "illisible", "incorrect", "mauvais", "inefficace", "négligé", "ambigu",
    ]

    donnees: list[tuple[str, int]] = []
    for i, nom in enumerate(noms):
        donnees.append((f"Le {nom} est {positifs[i]} et bien documenté", 1))
        donnees.append((
            f"Ce {nom} fonctionne correctement et reste {positifs[-i-1]}", 1
        ))
        donnees.append((f"Le {nom} est {negatifs[i]} et mal documenté", 0))
        donnees.append((f"Ce {nom} ne fonctionne pas et reste {negatifs[-i-1]}", 0))
    return donnees

def creer_corpus_si_absent(chemin: Path = CHEMIN_CORPUS) -> None:
    """Crée un petit corpus local si le fichier CSV n'existe pas."""
    if chemin.exists():
        return
    df = pd.DataFrame(construire_donnees(), columns=["texte", "sentiment"])
    try:
        df.to_csv(chemin, index=False, mode="x")
    except FileExistsError:
        pass

def nettoyer_texte(texte: str) -> str:
    """Nettoie un texte court en préservant les lettres Unicode et les négations."""
    texte = texte.casefold()
    texte = "".join(
        caractere if caractere.isalpha() or caractere.isspace() else " "
        for caractere in texte
    )
    texte = re.sub(r"\s+", " ", texte).strip()
    mots = [mot for mot in texte.split() if mot not in MOTS_OUTILS]
    return " ".join(mots)

def charger_et_preparer_corpus(chemin: Path = CHEMIN_CORPUS) -> pd.DataFrame:
    """Charge le corpus et ajoute une colonne nettoyée."""
    df = pd.read_csv(chemin)
    colonnes = {"texte", "sentiment"}
    if colonnes - set(df.columns):
        raise ValueError(
            "Le corpus doit contenir les colonnes 'texte' et 'sentiment'."
        )
    if df.empty or df[["texte", "sentiment"]].isna().any().any():
        raise ValueError("Le corpus doit être non vide et sans valeur manquante.")
    df = df.copy()
    if not df["sentiment"].isin([0, 1]).all():
        raise ValueError("Les étiquettes doivent valoir exactement 0 ou 1.")
    df["sentiment"] = df["sentiment"].astype(int)
    df["texte_nettoye"] = df["texte"].astype(str).apply(nettoyer_texte)
    if df["texte_nettoye"].eq("").any():
        raise ValueError("Un texte est vide après nettoyage.")
    if df["texte_nettoye"].duplicated().any():
        raise ValueError(
            "Les textes nettoyés doivent être distincts avant découpage."
        )
    effectifs = df["sentiment"].value_counts()
    if set(effectifs.index) != {0, 1} or effectifs.min() < 2:
        raise ValueError("Au moins deux textes par classe sont requis.")
    return df

def creer_pipeline() -> Pipeline:
    """Construit le prétraitement et le classifieur, sans les ajuster."""
    return Pipeline(steps=[
        ('tfidf', TfidfVectorizer(ngram_range=(1, 2), min_df=1)),
        ('clf', LogisticRegression(max_iter=1000, random_state=GRAINE))])

def entrainer_modele(df: pd.DataFrame) -> tuple[Pipeline, np.ndarray,
    np.ndarray, np.ndarray]:
    """Entraîne une régression logistique sur les textes nettoyés."""
    X = df['texte_nettoye'].values
    y = df['sentiment'].values
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3,
        stratify=y, random_state=GRAINE)
    modele = creer_pipeline()
    modele.fit(X_train, y_train)
    y_pred = modele.predict(X_test)
    print('=== Rapport de classification ===')
    print(classification_report(y_test, y_pred, digits=3, zero_division=0))
    print(confusion_matrix(y_test, y_pred, labels=[0, 1]))
    return (modele, X_test, y_test, y_pred)

def tracer_matrice_confusion(y_test: np.ndarray, y_pred: np.ndarray) -> None:
    """Sauvegarde la matrice de confusion du classifieur."""
    fig, ax = plt.subplots(figsize=(4.8, 4.2))
    ConfusionMatrixDisplay.from_predictions(
        y_test,
        y_pred,
        labels=[0, 1], display_labels=["négatif", "positif"],
        cmap="Greys",
        colorbar=False,
        ax=ax,
    )
    ax.set_title("Matrice de confusion", fontweight="bold")
    ax.set_xlabel("Sentiment prédit", fontweight="bold")
    ax.set_ylabel("Sentiment réel", fontweight="bold")
    plt.tight_layout()
    plt.savefig("t2_proj12_confusion.png", dpi=300, bbox_inches="tight")
    plt.show()

def extraire_termes(modele: Pipeline, n_mots: int = 8) -> tuple[np.ndarray, np.ndarray]:
    """Extrait les termes et leurs coefficients extrêmes."""
    vectoriseur = modele.named_steps['tfidf']
    classifieur = modele.named_steps['clf']
    noms = np.array(vectoriseur.get_feature_names_out())
    coef = classifieur.coef_[0]
    if type(n_mots) is not int or n_mots < 1:
        raise ValueError('n_mots doit être un entier strictement positif.')
    ordre = np.argsort(coef)
    indices_neg = ordre[coef[ordre] < 0][:n_mots]
    indices_pos = ordre[coef[ordre] > 0][-n_mots:]
    mots = np.concatenate([noms[indices_neg], noms[indices_pos]])
    poids = np.concatenate([coef[indices_neg], coef[indices_pos]])
    return (mots, poids)

def tracer_mots_influents(modele: Pipeline, n_mots: int = 8) -> None:
    """Affiche les mots les plus associés aux classes négative et positive."""
    mots, poids = extraire_termes(modele, n_mots)
    fig, ax = plt.subplots(figsize=(8, 5))
    positions = np.arange(len(mots))
    ax.barh(positions, poids)
    ax.set_yticks(positions)
    ax.set_yticklabels(mots)
    ax.axvline(0.0, color='black', linewidth=1.0)
    ax.set_xlabel('Coefficient de la régression logistique', fontweight='bold')
    ax.set_title('Coefficients des mots et groupes de mots', fontweight='bold')
    plt.tight_layout()
    plt.savefig('t2_proj12_mots_influents.png', dpi=300, bbox_inches='tight')
    plt.show()

def main() -> None:
    plt.style.use("grayscale")
    plt.rcParams.update({"font.size": 12})
    creer_corpus_si_absent()
    df = charger_et_preparer_corpus()
    modele, X_test, y_test, y_pred = entrainer_modele(df)
    tracer_matrice_confusion(y_test, y_pred)
    tracer_mots_influents(modele, n_mots=8)

if __name__ == "__main__":
    main()
