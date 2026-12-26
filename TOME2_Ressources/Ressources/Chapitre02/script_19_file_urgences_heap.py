"""Script 2.19 : Ordonnancement de patients fictifs à priorité fixée."""

import heapq



def traiter_urgences(patients):
    """Renvoie les couples (priorité, nom), sans réordonner les ex aequo."""
    tas = []
    for ordre, (priorite, nom) in enumerate(patients):
        if type(priorite) is not int or priorite < 1:
            raise ValueError("La priorité doit être un entier au moins "
                             "égal à 1.")
        heapq.heappush(tas, (priorite, ordre, nom))
    resultat = []
    while tas:
        priorite, _, nom = heapq.heappop(tas)
        resultat.append((priorite, nom))
    return resultat


if __name__ == "__main__":
    patients = [(3, "Mme Durand"),
                (1, "M. Martin"),
                (2, "Mme Bernard"),
                (1, "M. Leroy"),
                (4, "Mme Petit")]
    for priorite, nom in traiter_urgences(patients):
        print(f"Priorité {priorite} : {nom}")
