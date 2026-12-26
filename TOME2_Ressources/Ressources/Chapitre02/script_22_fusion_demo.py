"""Script 2.22 : Comparaison des ordres d'extraction après fusion."""

import heapq

from script_20_fusion_naive import fusion_tas_insertions
from script_21_fusion_heapify import fusion_tas_construction



def ordre_extraction(tas):
    """Extrait les éléments d'une copie, sans consommer le tas reçu."""
    copie = list(tas)
    resultat = []
    while copie:
        resultat.append(heapq.heappop(copie))
    return resultat


if __name__ == "__main__":
    tas_gauche = [(1, 0, "Martin"),
                  (3, 2, "Durand")]
    tas_droite = [(1, 1, "Leroy"),
                  (2, 3, "Bernard")]
    heapq.heapify(tas_gauche)
    heapq.heapify(tas_droite)
    premier = fusion_tas_insertions(tas_gauche, tas_droite)
    second = fusion_tas_construction(tas_gauche, tas_droite)
    assert ordre_extraction(premier) == ordre_extraction(second)
    for priorite, ordre, nom in ordre_extraction(second):
        print(priorite, ordre, nom)
