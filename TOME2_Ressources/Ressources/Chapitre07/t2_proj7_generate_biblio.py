"""Crée les trois références fictives illustrées au projet 7."""
import csv
from pathlib import Path

COLONNES = ["titre", "auteurs", "annee", "mots_cles", "type_doc"]
REFERENCES = [
    ["Analyse d'un ressort", "A. Exemple", "2024", "mesures, mécanique", "Rapport"],
    ["Itinéraires sur un graphe", "B. Exemple", "2025", "algorithmes, graphes", "Note"],
    ["Mesures multi-capteurs", "C. Exemple", "2025", "capteurs, signaux", "Rapport"],
]

def generer_bibliotheque(chemin="biblio_exemple.csv"):
    """Écrit le CSV de démonstration sans écraser un fichier existant."""
    with Path(chemin).open("x", encoding="utf-8", newline="") as fichier:
        ecrivain = csv.writer(fichier, lineterminator="\n")
        ecrivain.writerow(COLONNES)
        ecrivain.writerows(REFERENCES)

if __name__ == "__main__":
    generer_bibliotheque()
