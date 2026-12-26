"""Crée les données du chapitre sans écraser un fichier existant."""

import json
from pathlib import Path
import sys

CHEMIN_RESEAU = Path(__file__).resolve().parent / "donnees" / "reseau.json"

def construire_document_exemple():
    """Renvoie les données déterministes ; G est une station isolée."""
    return {"stations": ["A", "B", "C", "D", "E", "F", "G"],
            "liaisons": [["A", "B", 5], ["A", "C", 10], ["B", "C", 3],
                         ["B", "D", 7], ["C", "D", 4], ["C", "E", 8],
                         ["D", "F", 6], ["E", "F", 5]]}

def generer_donnees(chemin_fichier=CHEMIN_RESEAU):
    """Crée le JSON ; lève FileExistsError si le fichier existe déjà."""
    chemin_fichier = Path(chemin_fichier)
    chemin_fichier.parent.mkdir(parents=True, exist_ok=True)
    with chemin_fichier.open("x", encoding="utf-8") as fichier:
        json.dump(construire_document_exemple(), fichier,
                  ensure_ascii=False, indent=2)
        fichier.write("\n")

def main():
    try:
        generer_donnees()
    except FileExistsError:
        print("Le fichier existe déjà ; il a été conservé. "
            "Pour régénérer les données, renommez d'abord "
            "donnees/reseau.json.",
            file=sys.stderr)
        return 1
    except OSError as erreur:
        print(f"Création impossible : {erreur}", file=sys.stderr)
        return 1
    print(f"Fichier créé : {CHEMIN_RESEAU}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
