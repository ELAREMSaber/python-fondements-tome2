"""Script 2.21 : Fusion de tas par construction linéaire."""

import heapq



def fusion_tas_construction(tas_gauche, tas_droite):
    """Construit un nouveau tas contenant toutes les entrées reçues."""
    resultat = list(tas_gauche)
    resultat.extend(tas_droite)
    heapq.heapify(resultat)
    return resultat
