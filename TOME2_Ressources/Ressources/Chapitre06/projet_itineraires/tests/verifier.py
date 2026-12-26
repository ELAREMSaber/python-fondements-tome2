from copy import deepcopy
from generer_donnees import construire_document_exemple
from itineraires.calcul import chercher_itineraire
from itineraires.reseau import construire_reseau

def attendre_erreur(exception, fonction, *arguments):
    """Fait échouer le test si l'exception attendue n'est pas levée."""
    try:
        fonction(*arguments)
    except exception:
        return
    raise AssertionError(f"Exception attendue : {exception.__name__}")

def verifier_calcul():
    reseau = construire_reseau(construire_document_exemple())
    copie = deepcopy(reseau)
    # Cas nominaux : contrôler le contrat, sans imposer le départage.
    chemin, cout = chercher_itineraire(reseau, "A", "F")
    assert chemin[0] == "A" and chemin[-1] == "F"
    assert cout == 18
    arcs = list(zip(chemin, chemin[1:]))
    assert all(a in reseau[d] for d, a in arcs)
    assert sum(reseau[d][a] for d, a in arcs) == cout
    assert chercher_itineraire(reseau, "A", "C") == (["A", "B", "C"], 8)
    # Cas limites : identité, inaccessibilité, poids nuls et grands entiers.
    assert chercher_itineraire(reseau, "A", "A") == (["A"], 0)
    assert chercher_itineraire(reseau, "G", "G") == (["G"], 0)
    assert chercher_itineraire(reseau, "A", "G") is None
    assert chercher_itineraire(reseau, "F", "A") is None
    document = {"stations": ["A", "B"],
                "liaisons": [["A", "A", 0], ["A", "B", 0]]}
    assert chercher_itineraire(construire_reseau(document), "A", "B"
    ) == (["A", "B"], 0)
    document["liaisons"] = [["A", "B", 10**30]]
    assert chercher_itineraire(construire_reseau(document), "A", "B"
    ) == (["A", "B"], 10**30)
    # Demandes incorrectes, puis absence de modification du réseau initial.
    attendre_erreur(ValueError, chercher_itineraire, reseau, "Z", "A")
    attendre_erreur(ValueError, chercher_itineraire, reseau, "A", "Z")
    attendre_erreur(ValueError, chercher_itineraire, reseau, None, "F")
    assert reseau == copie

def verifier_validation():
    """Contrôle les refus du format et l'indépendance du document."""
    document = construire_document_exemple()
    avant = deepcopy(document)
    reseau = construire_reseau(document)
    assert document == avant
    reseau["A"]["B"] = 99
    assert document == avant
    assert reseau["G"] == {}
    assert construire_reseau({"stations": ["G"], "liaisons": []}) == {"G": {}}
    assert construire_reseau({"stations": ["A", "a"], "liaisons": [["A", "a", 0]]
    }) == {"A": {"a": 0}, "a": {}}
    documents_invalides = [None, [], {}, {"stations": ["A"]},
        {"stations": ["A"], "liaisons": [], "autre": 0},
        {"stations": [], "liaisons": []}, {"stations": ("A",), "liaisons": []},
        {"stations": ["A"], "liaisons": {}},
        {"stations": ["A", "A"], "liaisons": []}]
    for station in ("", " A", "A ", "\tA", 4, None):
        documents_invalides.append({"stations": [station], "liaisons": []})
    for liaison in (None, ("A", "B", 1), [], ["A", "B"],
                    ["A", "B", 1, 2], [3, "B", 1],
                    ["A", None, 1], ["A", "Z", 1], ["Z", "A", 1]):
        documents_invalides.append({"stations": ["A", "B"], "liaisons": [liaison]})
    for duree in (-1, True, False, 5.0, "5", None, float("inf"), float("nan")):
        documents_invalides.append({
            "stations": ["A", "B"], "liaisons": [["A", "B", duree]]})
    documents_invalides.append({"stations": ["A", "B"],
        "liaisons": [["A", "B", 5], ["A", "B", 5]]})
    for document in documents_invalides:
        attendre_erreur(ValueError, construire_reseau, document)

def verifier_lecture():
    """Sépare les erreurs de fichier des erreurs de contenu."""
    from pathlib import Path
    from tempfile import TemporaryDirectory
    from generer_donnees import generer_donnees
    from itineraires.reseau import charger_reseau

    with TemporaryDirectory() as dossier:
        chemin = Path(dossier) / "donnees" / "reseau.json"
        attendre_erreur(FileNotFoundError, charger_reseau, chemin)
        generer_donnees(chemin)
        attendu = construire_reseau(construire_document_exemple())
        contenu = chemin.read_bytes()
        assert charger_reseau(chemin) == attendu
        assert chemin.read_bytes() == contenu
        attendre_erreur(FileExistsError, generer_donnees, chemin)
        assert chemin.read_bytes() == contenu
        contenus_invalides = [b'{', b'[]', b'{"stations": [], "liaisons": []}',
            b'{"stations": ["A"], "stations": ["B"], "liaisons": []}',
            b'{"stations": ["A"], "liaisons": [], "liaisons": []}',
            b'{"stations": ["A"], "liaisons": [["A", "A", NaN]]}', b'\xff']
        for contenu in contenus_invalides:
            chemin.write_bytes(contenu)
            attendre_erreur(ValueError, charger_reseau, chemin)
            assert chemin.read_bytes() == contenu

def verifier_presentation():
    """Contrôle les deux formes du résultat, sans recherche supplémentaire."""
    from itineraires.presentation import formater_itineraire

    assert formater_itineraire(None) == "Aucun itinéraire disponible."
    resultat = (["A", "B", "D", "F"], 18)
    avant = deepcopy(resultat)
    assert formater_itineraire(resultat) == (
        "Itinéraire : A -> B -> D -> F\nDurée minimale : 18 min")
    assert resultat == avant
    assert formater_itineraire((["G"], 0)) == (
        "Itinéraire : G\nDurée minimale : 0 min")

def main():
    if not __debug__:
        raise SystemExit("Les vérifications exigent "
                         "une exécution sans -O ni -OO.")
    verifier_validation()
    verifier_lecture()
    verifier_presentation()
    verifier_calcul()
    print("Vérifications réussies : "
          "validation, lecture, présentation, calcul.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
