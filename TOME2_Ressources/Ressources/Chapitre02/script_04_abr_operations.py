"""Script 2.4 : Recherche, insertion et suppression dans un ABR."""

class NoeudABR:
    """Nœud d'arbre binaire de recherche à clés distinctes."""

    def __init__(self, cle, valeur):
        self.cle, self.valeur = cle, valeur
        self.gauche = self.droite = None

def abr_rechercher(racine, cle):
    """Renvoie le nœud de clé cle, ou None ; coût O(h + 1)."""
    noeud = racine
    while noeud is not None and noeud.cle != cle:
        noeud = noeud.gauche if cle < noeud.cle else noeud.droite
    return noeud

def abr_inserer(racine, cle, valeur):
    """Insère ou met à jour ; renvoie la racine, éventuellement nouvelle."""
    if racine is None:
        return NoeudABR(cle, valeur)
    if cle < racine.cle:
        racine.gauche = abr_inserer(racine.gauche, cle, valeur)
    elif racine.cle < cle:
        racine.droite = abr_inserer(racine.droite, cle, valeur)
    else:
        racine.valeur = valeur
    return racine

def abr_supprimer(racine, cle):
    """Supprime cle si elle est présente ; renvoie la nouvelle racine."""
    if racine is None:
        return None
    if cle < racine.cle:
        racine.gauche = abr_supprimer(racine.gauche, cle)
    elif racine.cle < cle:
        racine.droite = abr_supprimer(racine.droite, cle)
    elif racine.gauche is None:
        return racine.droite
    elif racine.droite is None:
        return racine.gauche
    else:
        # Deux enfants : le successeur est le minimum du sous-arbre droit.
        successeur = racine.droite
        while successeur.gauche is not None:
            successeur = successeur.gauche
        racine.cle, racine.valeur = successeur.cle, successeur.valeur
        racine.droite = abr_supprimer(racine.droite, successeur.cle)
    return racine


if __name__ == "__main__":
    racine = None
    for cle in [50, 30, 70, 20, 40, 60, 80]:
        racine = abr_inserer(racine, cle, str(cle))
    racine = abr_supprimer(racine, 30)      # nœud à deux enfants
    racine = abr_supprimer(racine, 80)      # feuille
    print(abr_rechercher(racine, 40).valeur, abr_rechercher(racine, 30))
