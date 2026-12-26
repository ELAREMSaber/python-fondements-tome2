"""Vérifications exécutables des exercices 2, 3, 5 et 6."""

import csv
from pathlib import Path
from tempfile import TemporaryDirectory

from generer_donnees import construire_document_exemple
from itineraires.calcul import chercher_itineraire
from itineraires.reseau import construire_reseau
from solutions.catalogue import rechercher_auteur
from solutions.export import exporter_itineraire
from solutions.presentation import formater_liste, formater_bilan
from tests.verifier import attendre_erreur

def verifier_contrat():
    reseau = construire_reseau(construire_document_exemple())
    resultat = chercher_itineraire(reseau, "A", "F")
    assert resultat is not None
    stations, cout = resultat
    assert stations[0] == "A" and stations[-1] == "F"
    assert cout == 18
    arcs = list(zip(stations, stations[1:]))
    assert all(arrivee in reseau[depart] for depart, arrivee in arcs)
    assert sum(reseau[depart][arrivee] for depart, arrivee in arcs) == cout
    assert chercher_itineraire(reseau, "A", "C") == (["A", "B", "C"], 8)
    assert chercher_itineraire(reseau, "F", "A") is None
    assert chercher_itineraire(reseau, "A", "G") is None
    assert chercher_itineraire(reseau, "G", "G") == (["G"], 0)
    attendre_erreur(ValueError, chercher_itineraire, reseau, "Z", "A")

def verifier_export():
    with TemporaryDirectory() as dossier:
        chemin = Path(dossier) / "itineraire.csv"
        attendre_erreur(ValueError, exporter_itineraire, chemin, None)
        assert not chemin.exists()
        resultat = (["A, gare", 'B "centre"', "École"], 18)
        exporter_itineraire(chemin, resultat)
        with chemin.open(encoding="utf-8", newline="") as fichier:
            assert list(csv.reader(fichier)) == [
                ["ordre", "station"], ["1", "A, gare"],
                ["2", 'B "centre"'], ["3", "École"]]
        avant = chemin.read_bytes()
        attendre_erreur(FileExistsError, exporter_itineraire, chemin, resultat)
        assert chemin.read_bytes() == avant

def verifier_independance():
    from copy import deepcopy

    document = {"stations": ["A", "B", "G"], "liaisons": [["A", "B", 5]]}
    reference = deepcopy(document)
    reseau = construire_reseau(document)
    copie = dict(reseau)
    assert copie is not reseau
    assert copie["A"] is reseau["A"]
    copie["A"]["B"] = 99
    assert reseau["A"]["B"] == 99  # Le voisinage est partagé.

    # Repartir des données initiales pour la copie indépendante.
    reseau = construire_reseau(document)
    copie = {nom: dict(voisins) for nom, voisins in reseau.items()}
    assert copie["A"] is not reseau["A"]
    copie["A"]["B"] = 99
    assert reseau["A"]["B"] == 5
    assert reseau["G"] == {}  # La station isolée est conservée.

    # La construction et la modification du réseau préservent le document.
    reseau["A"]["B"] = 9
    reseau["G"]["A"] = 1
    assert document == reference

    # La recherche préserve également le réseau reçu.
    reseau = construire_reseau(document)
    avant = deepcopy(reseau)
    assert chercher_itineraire(reseau, "A", "B") == (["A", "B"], 5)
    assert reseau == avant

def verifier_catalogue():
    catalogue = [{"titre": "Graphes", "auteur": "Martin", "annee": 2024},
        {"titre": "Interfaces", "auteur": "Durand", "annee": 2023},
        {"titre": "Algorithmes", "auteur": "Martin", "annee": 2025}]
    selection = rechercher_auteur(catalogue, " MARTIN ")
    assert [livre["titre"] for livre in selection] == ["Graphes", "Algorithmes"]
    print(formater_liste(selection))
    print(formater_bilan(selection))
    assert rechercher_auteur(catalogue, "Auteur absent") == []
    attendre_erreur(ValueError, rechercher_auteur, catalogue, "  ")
    selection[0]["titre"] = "Titre modifié"
    assert catalogue[0]["titre"] == "Graphes"
    import unicodedata
    auteur = "Émile Zola"
    notices = [{"titre": "Exemple", "auteur": auteur, "annee": 2026}]
    requete = unicodedata.normalize("NFD", " ÉMILE ZOLA ")
    assert rechercher_auteur(notices, requete) == notices
    assert formater_liste([]) == "Aucun livre."
    assert formater_bilan([]) == "Nombre d'ouvrages : 0"

def main():
    if not __debug__:
        raise SystemExit("Les vérifications exigent "
                         "une exécution sans -O ni -OO.")
    verifier_contrat()
    verifier_export()
    verifier_independance()
    verifier_catalogue()
    print("Vérifications des solutions réussies.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
