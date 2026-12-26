"""Script 2.25 : Validation récursive d'un ABR par bornes strictes."""

def est_abr_recursif(noeud, borne_basse=None, borne_haute=None):
    """Vérifie l'ordre strict ; None signifie ici une borne absente."""
    if noeud is None:
        return True
    valeur = noeud.valeur
    if borne_basse is not None and not borne_basse < valeur:
        return False
    if borne_haute is not None and not valeur < borne_haute:
        return False
    return (est_abr_recursif(noeud.gauche, borne_basse, valeur)
            and est_abr_recursif(noeud.droite, valeur, borne_haute))
