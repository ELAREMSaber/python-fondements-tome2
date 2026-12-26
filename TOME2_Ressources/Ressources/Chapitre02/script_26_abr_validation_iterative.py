"""Script 2.26 : Validation itérative par parcours infixé."""

def est_abr_iteratif(racine):
    """Vérifie la croissance stricte du parcours infixé d'un arbre valide."""
    pile = []
    courant = racine
    precedente = None
    while pile or courant is not None:
        while courant is not None:
            pile.append(courant)
            courant = courant.gauche
        courant = pile.pop()
        if precedente is not None and not precedente < courant.valeur:
            return False
        precedente = courant.valeur
        courant = courant.droite
    return True
