"""Script 2.1 : Pile et file de priorité avec ordre d'arrivée."""

import heapq
from itertools import count


if __name__ == "__main__":
    pile = []
    pile.append(10)
    pile.append(20)
    print("Sommet retiré :", pile.pop())

    file_prioritaire = []
    ordre_arrivee = count()
    for priorite, tache in [(2, "tâche moyenne"),
                            (1, "tâche urgente"),
                            (1, "autre tâche urgente")]:
        # Le compteur unique départage les ex aequo, sans comparer les tâches.
        entree = (priorite, next(ordre_arrivee), tache)
        heapq.heappush(file_prioritaire, entree)

    while file_prioritaire:
        priorite, _, tache = heapq.heappop(file_prioritaire)
        print(f"Priorité {priorite} : {tache}")
