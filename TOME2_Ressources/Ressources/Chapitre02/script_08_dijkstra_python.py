"""Script 2.8 : Dijkstra : distances et prédécesseurs."""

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

graphe_dijkstra = {"A": {"B": 1, "C": 4},
                   "B": {"A": 1, "C": 2, "D": 5},
                   "C": {"A": 4, "B": 2, "D": 1},
                   "D": {"B": 5, "C": 1}}
