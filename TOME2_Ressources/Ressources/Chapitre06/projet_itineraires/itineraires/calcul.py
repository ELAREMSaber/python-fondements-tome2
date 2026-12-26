"""Recherche d'itinéraires par réutilisation des algorithmes du chapitre 2."""

import heapq

import math

from itertools import count

def dijkstra(graphe, source):
    """Renvoie (distances, prédécesseurs) pour des poids positifs ou nuls."""
    calcul_flottant = verifier_graphe_dijkstra(graphe, source)
    distances = dict.fromkeys(graphe, math.inf)
    distances[source] = 0.0 if calcul_flottant else 0
    # La source se désigne elle-même : None reste utilisable comme sommet.
    predecesseurs = {source: source}
    compteur = count()
    tas = [(distances[source], next(compteur), source)]

    while tas:
        distance, _, sommet = heapq.heappop(tas)
        if distance != distances[sommet]:
            continue  # Une meilleure entrée a remplacé celle-ci.
        for voisin, poids in graphe[sommet].items():
            candidate = distance + poids
            if type(candidate) is float and not math.isfinite(candidate):
                raise OverflowError("Une somme de poids dépasse la capacité "
                                    "des flottants.")
            if candidate < distances[voisin]:
                distances[voisin] = candidate
                predecesseurs[voisin] = sommet
                heapq.heappush(tas, (candidate, next(compteur), voisin))
    return distances, predecesseurs

def verifier_graphe_dijkstra(graphe, source):
    """Valide le graphe et indique si le calcul utilise des flottants."""
    if source not in graphe:
        raise ValueError("La source doit appartenir au graphe.")
    calcul_flottant = False
    for voisins in graphe.values():
        for voisin, poids in voisins.items():
            if voisin not in graphe:
                raise ValueError("Chaque destination doit être une clé du "
                                 "graphe.")
            if type(poids) not in (int, float):
                raise TypeError("Un poids doit être un entier ou un "
                                "flottant.")
            if (poids < 0
                    or (type(poids) is float and not math.isfinite(poids))):
                raise ValueError("Les poids doivent être finis et positifs "
                                 "ou nuls.")
            if type(poids) is float:
                calcul_flottant = True
    return calcul_flottant

def reconstruire_chemin(predecesseurs, source, cible):
    """Reconstruit un chemin ; renvoie None pour une cible inaccessible."""
    if source not in predecesseurs:
        raise ValueError("La source est absente des prédécesseurs fournis.")
    if predecesseurs[source] is not source and predecesseurs[source] != source:
        raise ValueError("La source ne correspond pas aux prédécesseurs fournis.")
    if cible not in predecesseurs:
        return None
    chemin = []
    visites = set()
    sommet = cible
    while sommet is not source and sommet != source:
        if sommet in visites or sommet not in predecesseurs:
            raise ValueError("Chaîne de prédécesseurs incohérente.")
        visites.add(sommet)
        chemin.append(sommet)
        sommet = predecesseurs[sommet]
    chemin.append(source)
    chemin.reverse()
    return chemin

def chercher_itineraire(reseau, depart, arrivee):
    """Renvoie (chemin, coût entier) ou None si aucun chemin n'existe.

    reseau est le dictionnaire valide produit par construire_reseau.
    Les deux stations doivent être déclarées ; sinon ValueError est levée.
    Les entrées ne sont pas modifiées. En cas d'égalité, un des chemins
    optimaux est renvoyé, sans garantie sur son choix.
    """
    if not isinstance(depart, str) or depart not in reseau:
        raise ValueError(f"Station de départ inconnue : {depart!r}.")
    if not isinstance(arrivee, str) or arrivee not in reseau:
        raise ValueError(f"Station d'arrivée inconnue : {arrivee!r}.")
    distances, predecesseurs = dijkstra(reseau, depart)
    chemin = reconstruire_chemin(predecesseurs, depart, arrivee)
    if chemin is None:
        return None
    return chemin, distances[arrivee]
