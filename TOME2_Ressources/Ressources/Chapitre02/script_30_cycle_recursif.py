"""Script 2.30 : Détection récursive par trois états d'exploration."""

def a_cycle_recursif(graphe):
    """Détecte un cycle orienté ; une destination absente est terminale."""
    etats = {}

    def explorer(sommet):
        etats[sommet] = "gris"
        for voisin in graphe.get(sommet, []):
            etat = etats.get(voisin, "blanc")
            if etat == "gris":
                return True
            if etat == "blanc" and explorer(voisin):
                return True
        etats[sommet] = "noir"
        return False

    for sommet in graphe:
        if etats.get(sommet, "blanc") == "blanc" and explorer(sommet):
            return True
    return False
