"""Script 2.10 : Reconstruction d'un chemin à partir des prédécesseurs."""

from script_08_dijkstra_python import dijkstra, graphe_dijkstra


def reconstruire_chemin(predecesseurs, source, cible):
    """Reconstruit un chemin ; renvoie None pour une cible inaccessible."""
    if source not in predecesseurs:
        raise ValueError("La source est absente des prédécesseurs fournis.")
    if (predecesseurs[source] is not source
            and predecesseurs[source] != source):
        raise ValueError("La source ne correspond pas aux prédécesseurs "
                         "fournis.")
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


if __name__ == "__main__":
    distances, predecesseurs = dijkstra(graphe_dijkstra, "A")
    print("Distance vers D :", distances["D"])
    print("Chemin vers D :", reconstruire_chemin(predecesseurs, "A", "D"))
