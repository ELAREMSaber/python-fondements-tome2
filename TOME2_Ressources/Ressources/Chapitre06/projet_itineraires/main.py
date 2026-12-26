"""Point d'entrée en console ; son import ne lance pas l'application."""

from pathlib import Path
import sys

from itineraires.calcul import chercher_itineraire
from itineraires.presentation import formater_itineraire
from itineraires.reseau import charger_reseau

CHEMIN_RESEAU = (Path(__file__).resolve().parent / "donnees" / "reseau.json")
AIDE = ("Usage : python main.py [DEPART ARRIVEE]\n"
        "Sans argument : trajet A -> F.")

def main(arguments=None):
    """Affiche un itinéraire et renvoie le code de sortie du programme."""
    arguments = sys.argv[1:] if arguments is None else arguments
    if arguments in (["-h"], ["--help"]):
        print(AIDE)
        return 0
    if len(arguments) not in (0, 2):
        print(AIDE, file=sys.stderr)
        return 2
    depart, arrivee = arguments if arguments else ("A", "F")

    try:
        reseau = charger_reseau(CHEMIN_RESEAU)
        resultat = chercher_itineraire(reseau, depart, arrivee)
    except FileNotFoundError:
        generateur = (Path(__file__).resolve().parent / "generer_donnees.py")
        print(f'Fichier absent : {CHEMIN_RESEAU}\n'
            f'Lancez : python "{generateur}"', file=sys.stderr)
        return 1
    except (ValueError, OSError) as erreur:
        print(f"Erreur : {erreur}", file=sys.stderr)
        return 1
    print(formater_itineraire(resultat))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
