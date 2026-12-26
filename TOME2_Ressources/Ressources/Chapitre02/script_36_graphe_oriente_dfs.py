"""Script 2.36 : Graphe orienté avec consultation protégée et parcours."""

class GrapheOriente:
    """Graphe à sommets hachables ; les boucles sont autorisées."""

    def __init__(self):
        self._adjacence = {}

    def ajouter_sommet(self, sommet):
        """Ajoute un sommet uniquement s'il est absent."""
        if sommet not in self._adjacence:
            self._adjacence[sommet] = []

    def ajouter_arc(self, source, destination):
        """Crée les extrémités nécessaires et ajoute l'arc sans doublon."""
        self.ajouter_sommet(source)
        self.ajouter_sommet(destination)
        if destination not in self._adjacence[source]:
            self._adjacence[source].append(destination)

    def voisins(self, sommet):
        """Renvoie une copie ; un sommet absent déclenche KeyError."""
        return self._adjacence[sommet].copy()

    def parcours_profondeur(self, depart):
        """Renvoie le parcours depuis depart ; celui-ci doit exister."""
        if depart not in self._adjacence:
            raise KeyError(depart)
        visites = set()
        ordre = []

        def explorer(sommet):
            visites.add(sommet)
            ordre.append(sommet)
            for voisin in self._adjacence[sommet]:
                if voisin not in visites:
                    explorer(voisin)

        explorer(depart)
        return ordre
