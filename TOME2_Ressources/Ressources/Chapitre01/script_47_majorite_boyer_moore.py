"""Script 1.47 : Élément majoritaire par l'algorithme de Boyer-Moore."""

def element_majoritaire_boyer_moore(table):
    """Renvoie l'élément majoritaire, ou None, en O(n) et mémoire O(1)."""
    candidat, compteur = None, 0
    for x in table:                 # Phase 1 : éliminations par paires
        if compteur == 0:
            candidat, compteur = x, 1
        elif x == candidat:
            compteur += 1
        else:
            compteur -= 1
    # Phase 2 : vérification du seul candidat possible.
    if compteur > 0 and table.count(candidat) > len(table) // 2:
        return candidat
    return None


if __name__ == "__main__":
    print(element_majoritaire_boyer_moore([2, 2, 1, 2, 3, 2, 2]))  # 2
    print(element_majoritaire_boyer_moore([1, 2, 3, 2, 3, 1]))     # None
