import json
from pathlib import Path

def objet_sans_doublon(paires):
    """Construit un objet JSON en refusant les clés répétées."""
    objet = {}
    for cle, valeur in paires:
        if cle in objet:
            raise ValueError(f"Clé JSON répétée : {cle!r}.")
        objet[cle] = valeur
    return objet

def construire_reseau(document):
    """Construit un dictionnaire d'adjacence sans modifier document.

    Le document contient les seules clés stations et liaisons. Les noms
    sont non vides, sans espaces périphériques. Une durée est un
    entier Python positif ou nul (un booléen ne constitue pas une durée).
    Toute violation de ce contrat lève ValueError.
    """
    if (not isinstance(document, dict)
            or set(document) != {"stations", "liaisons"}):
        raise ValueError("Le document doit contenir exactement les clés "
            "stations et liaisons.")
    stations = document["stations"]
    liaisons = document["liaisons"]
    if not isinstance(stations, list) or not stations:
        raise ValueError("stations doit être une liste non vide.")
    if not isinstance(liaisons, list):
        raise ValueError("liaisons doit être une liste.")

    reseau = {}
    for station in stations:
        if (not isinstance(station, str) or not station
                or station != station.strip()):
            raise ValueError("Chaque station doit avoir un nom non vide "
                "sans espaces périphériques.")
        if station in reseau:
            raise ValueError(f"Station déclarée plusieurs fois : {station}.")
        reseau[station] = {}

    for liaison in liaisons:
        if not isinstance(liaison, list) or len(liaison) != 3:
            raise ValueError("Chaque liaison doit être une liste "
                "[depart, arrivee, duree].")
        depart, arrivee, duree = liaison
        if not isinstance(depart, str) or not isinstance(arrivee, str):
            raise ValueError("Les extrémités d'une liaison doivent être "
                "des noms de stations.")
        if depart not in reseau or arrivee not in reseau:
            raise ValueError("Station non déclarée dans la liaison "
                f"{depart!r} -> {arrivee!r}.")
        if type(duree) is not int or duree < 0:
            raise ValueError("Une durée doit être un entier positif ou nul, "
                "hors booléens.")
        if arrivee in reseau[depart]:
            raise ValueError("Liaison déclarée plusieurs fois : "
                f"{depart} -> {arrivee}.")
        reseau[depart][arrivee] = duree
    return reseau

def charger_reseau(chemin_fichier):
    """Lit un JSON UTF-8 puis construit le réseau décrit par ce document.

    Les erreurs de fichier (OSError) restent distinctes des erreurs de
    contenu (ValueError). Aucun fichier n'est créé ni modifié.
    """
    with Path(chemin_fichier).open("r", encoding="utf-8") as fichier:
        try:
            document = json.load(fichier,
                object_pairs_hook=objet_sans_doublon)
        except UnicodeDecodeError as erreur:
            raise ValueError("Le fichier doit être "
                             "encodé en UTF-8.") from erreur
        except json.JSONDecodeError as erreur:
            raise ValueError(f"JSON invalide : ligne {erreur.lineno}, "
                f"colonne {erreur.colno}.") from erreur
    return construire_reseau(document)
