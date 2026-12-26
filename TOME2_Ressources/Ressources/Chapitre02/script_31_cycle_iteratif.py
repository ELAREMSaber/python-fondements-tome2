"""Script 2.31 : Détection itérative avec conservation de l'état des parcours."""

def a_cycle_iteratif(graphe):
    """Simule la récursion par une pile de couples sommet-itérateur."""
    etats = {}
    for depart in graphe:
        if etats.get(depart, "blanc") != "blanc":
            continue
        etats[depart] = "gris"
        pile = [(depart, iter(graphe.get(depart, [])))]
        while pile:
            sommet, voisins = pile[-1]
            try:
                voisin = next(voisins)
            except StopIteration:
                etats[sommet] = "noir"  # Tous les successeurs sont examinés.
                pile.pop()
                continue
            etat = etats.get(voisin, "blanc")
            if etat == "gris":
                return True
            if etat == "blanc":
                etats[voisin] = "gris"
                pile.append((voisin, iter(graphe.get(voisin, []))))
    return False
