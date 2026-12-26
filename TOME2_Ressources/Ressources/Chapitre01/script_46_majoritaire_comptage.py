"""Script 1.46 : Élément majoritaire par comptage direct."""

def element_majoritaire_comptage(tab):
    """Renvoie l'entier majoritaire, ou None, par comptage progressif."""
    frequences = {}
    seuil = len(tab) // 2
    for x in tab:
        frequences[x] = frequences.get(x, 0) + 1
        if frequences[x] > seuil:
            return x
    return None
