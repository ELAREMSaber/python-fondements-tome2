"""Script 1.45 : Élément majoritaire par division et conquête."""

def _compter_occurrences(table, valeur, debut, fin):
    """Compte valeur dans table[debut:fin], sans copier le segment."""
    nombre = 0
    for i in range(debut, fin):
        if table[i] == valeur:
            nombre += 1
    return nombre

def _majoritaire_rec(table, debut, fin):
    """Renvoie le majoritaire du segment d'entiers, ou None."""
    taille = fin - debut
    if taille == 0:
        return None
    if taille == 1:
        return table[debut]

    milieu = debut + taille // 2
    gauche = _majoritaire_rec(table, debut, milieu)
    droite = _majoritaire_rec(table, milieu, fin)
    if gauche is not None and gauche == droite:
        return gauche
    # Un majoritaire global doit être majoritaire dans une moitié.
    for candidat in (gauche, droite):
        if candidat is not None:
            nombre = _compter_occurrences(table, candidat, debut, fin)
            if nombre > taille // 2:
                return candidat
    return None

def element_majoritaire_diviser_pour_regner(table):
    """Renvoie l'entier présent dans plus de la moitié des cases, ou None."""
    return _majoritaire_rec(table, 0, len(table))


if __name__ == "__main__":
    print(element_majoritaire_diviser_pour_regner([2, 2, 1, 2, 3, 2, 2]))
    print(element_majoritaire_diviser_pour_regner([1, 2, 3, 2, 3, 1]))
