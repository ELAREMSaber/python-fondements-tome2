"""Script 1.28 : Sélection gloutonne d'activités par date de fin."""

def selection_activites(activites):
    """Renvoie un nombre maximal d'activités deux à deux compatibles.

    activites : couples (debut, fin) avec debut < fin ; une fin égale
    à un début est compatible.
    """
    retenues = []
    fin_courante = None
    for debut, fin in sorted(activites, key=lambda a: a[1]):
        if fin_courante is None or debut >= fin_courante:
            retenues.append((debut, fin))
            fin_courante = fin
    return retenues


if __name__ == "__main__":
    demandes = [(8, 10), (9, 12), (10, 11), (11, 13), (12, 14),
                (13, 16), (14, 15), (15, 17), (9, 18)]
    print(selection_activites(demandes))
