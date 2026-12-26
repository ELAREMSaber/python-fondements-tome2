"""Script 2.34 : Recherche itérative du plus proche ancêtre commun."""

def ancetre_commun_iteratif(racine, premiere_cle, seconde_cle):
    """Même contrat que la version récursive, sans pile d'appels."""
    courant = racine
    while courant is not None:
        if premiere_cle < courant.valeur and seconde_cle < courant.valeur:
            courant = courant.gauche
        elif courant.valeur < premiere_cle and courant.valeur < seconde_cle:
            courant = courant.droite
        else:
            return courant
    return None
