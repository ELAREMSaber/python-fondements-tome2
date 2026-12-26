"""Script 2.20 : Fusion de tas par insertions successives."""

import heapq



def fusion_tas_insertions(tas_gauche, tas_droite):
    """Fusionne deux tas valides à compteurs globalement uniques."""
    resultat = list(tas_gauche)
    for entree in tas_droite:
        heapq.heappush(resultat, entree)
    return resultat
