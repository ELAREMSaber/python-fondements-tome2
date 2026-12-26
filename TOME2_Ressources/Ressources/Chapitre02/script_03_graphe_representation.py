"""Script 2.3 : Graphe orienté simple représenté par listes d'adjacence."""

class Graphe:
    """Graphe sans boucle ni arc répété, à sommets numérotés."""

    def __init__(self, nombre_sommets):
        if type(nombre_sommets) is not int or nombre_sommets < 0:
            raise ValueError("Le nombre de sommets doit être un entier "
                             "naturel.")
        self.nombre_sommets = nombre_sommets
        self.liste_adjacence = [[] for _ in range(nombre_sommets)]

    def ajouter_arc(self, source, destination):
        """Ajoute un arc, sans modifier le graphe si cet arc existe déjà."""
        for sommet in (source, destination):
            if (type(sommet) is not int
                    or not 0 <= sommet < self.nombre_sommets):
                raise ValueError("Indice de sommet invalide.")
        if source == destination:
            raise ValueError("Les boucles sont exclues de ce modèle.")
        # Cette recherche évite de représenter deux fois le même arc.
        voisins = self.liste_adjacence[source]
        if destination not in voisins:
            voisins.append(destination)


if __name__ == "__main__":
    graphe = Graphe(5)
    for source, destination in [(0, 1),
                                (0, 2),
                                (1, 3),
                                (2, 4)]:
        graphe.ajouter_arc(source, destination)
    print(graphe.liste_adjacence)
