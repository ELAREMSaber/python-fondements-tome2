"""Script 2.38 : Tri topologique avec choix lexicographique parmi les tâches disponibles."""

import heapq



def tri_topologique_kahn(graphe):
    """Renvoie un ordre topologique ; lève ValueError en cas de cycle."""
    degres_entrants = {}
    for source, voisins in graphe.items():
        if not isinstance(source, str):
            raise TypeError("Les noms de tâches doivent être des chaînes.")
        degres_entrants.setdefault(source, 0)
        for destination in voisins:
            if not isinstance(destination, str):
                raise TypeError("Les noms de tâches doivent être des "
                                "chaînes.")
            degres_entrants[destination] = (
                degres_entrants.get(destination, 0) + 1)

    disponibles = [sommet for sommet, degre in degres_entrants.items()
                   if degre == 0]
    heapq.heapify(disponibles)
    ordre = []
    while disponibles:
        sommet = heapq.heappop(disponibles)
        ordre.append(sommet)
        for voisin in graphe.get(sommet, []):
            degres_entrants[voisin] -= 1
            if degres_entrants[voisin] == 0:
                heapq.heappush(disponibles, voisin)
    if len(ordre) != len(degres_entrants):
        raise ValueError("Le graphe contient un cycle : aucun ordre valide.")
    return ordre
