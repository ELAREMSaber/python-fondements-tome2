"""Script 2.6 : Parcours en profondeur et en largeur d'un arbre."""

from collections import deque

from script_05_arbre_exemple import arbre_exemple



def parcours_profondeur(graphe, depart):
    """Renvoie l'ordre de découverte ; None représente une position vide."""
    visites = set()
    ordre = []

    def explorer(sommet):
        if sommet is None or sommet in visites:
            return
        visites.add(sommet)
        ordre.append(sommet)
        for voisin in graphe[sommet]:
            explorer(voisin)

    explorer(depart)
    return ordre

def parcours_largeur(graphe, depart):
    """Liste les sommets atteignables par ordre de découverte en largeur."""
    if depart is None:
        return []
    visites = {depart}
    file = deque([depart])
    ordre = []
    while file:
        sommet = file.popleft()
        ordre.append(sommet)
        for voisin in graphe[sommet]:
            if voisin is not None and voisin not in visites:
                visites.add(voisin)  # Une seule entrée par sommet.
                file.append(voisin)
    return ordre


if __name__ == "__main__":
    print("Profondeur :", " ".join(parcours_profondeur(arbre_exemple, "A")))
    print("Largeur :", " ".join(parcours_largeur(arbre_exemple, "A")))
