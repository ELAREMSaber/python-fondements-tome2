"""Script 1.29 : Utilisation d'une file de priorité avec   heapq."""

import heapq


if __name__ == "__main__":
    # Création d'une file de priorité
    file = []
    heapq.heappush(file, (5, 'tâche A'))
    heapq.heappush(file, (1, 'tâche B'))
    heapq.heappush(file, (3, 'tâche C'))

    while file:
        priorite, tache = heapq.heappop(file)
        print(f"Exécution : {tache} (priorité {priorite})")
