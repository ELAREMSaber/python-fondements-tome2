"""Script 1.11 : Recherche binaire récursive par bornes inclusives."""

def recherche_binaire_recursive(table, x, bas, haut):
    """Cherche x dans table[bas:haut+1], triée par ordre croissant."""
    # Si la zone de recherche est non vide
    if haut >= bas:
        milieu = (haut + bas) // 2  # Calcul de l'indice central
        if table[milieu] == x:
            return milieu            # Cas de base : valeur trouvée
        elif table[milieu] > x:
            # Recherche dans la moitié gauche
            return recherche_binaire_recursive(table, x, bas, milieu - 1)
        else:
            # Recherche dans la moitié droite
            return recherche_binaire_recursive(table, x, milieu + 1, haut)
    # Si l'élément n'est pas présent dans le tableau
    return -1
