"""Script 2.33 : Recherche récursive du plus proche ancêtre commun."""

def ancetre_commun(racine, premiere_cle, seconde_cle):
    """Renvoie l'ancêtre commun de deux clés présentes dans l'ABR."""
    if racine is None:
        return None
    if premiere_cle < racine.valeur and seconde_cle < racine.valeur:
        return ancetre_commun(racine.gauche, premiere_cle, seconde_cle)
    if racine.valeur < premiere_cle and racine.valeur < seconde_cle:
        return ancetre_commun(racine.droite, premiere_cle, seconde_cle)
    return racine
