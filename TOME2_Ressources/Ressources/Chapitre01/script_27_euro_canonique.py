"""Script 1.27 : Vérification finie de la canonicité de l'euro."""

from script_26_rendu_monnaie_glouton import rendu_monnaie

def verifier_systeme(pieces):
    """Renvoie le premier contre-exemple sous la borne, ou None."""
    pieces = list(pieces)
    if any(type(p) is not int or p <= 0 for p in pieces):
        raise ValueError("Les pièces doivent être des entiers positifs.")
    pieces = sorted(set(pieces))
    if len(pieces) < 3 or pieces[0] != 1:
        raise ValueError("Au moins trois valeurs distinctes, dont 1, "
                         "sont nécessaires à ce contrôle.")
    borne = pieces[-1] + pieces[-2]
    minimum = [0] + [borne] * (borne - 1)
    for montant in range(1, borne):
        minimum[montant] = 1 + min(minimum[montant - piece]
                                   for piece in pieces if piece <= montant)
        rendu = rendu_monnaie(montant, pieces)
        if len(rendu) != minimum[montant]:
            return montant
    return None


if __name__ == "__main__":
    print(verifier_systeme([1, 2, 5, 10, 20, 50, 100, 200]))
    print(verifier_systeme([1, 3, 4]))
