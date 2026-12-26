"""Script 1.26 : Algorithme glouton pour le rendu de monnaie."""

def rendu_monnaie(montant, pieces):
    """Renvoie un rendu glouton, ou None si ce choix échoue."""
    if type(montant) is not int or montant < 0:
        raise ValueError("Le montant doit être un entier naturel.")
    if any(type(p) is not int or p <= 0 for p in pieces):
        raise ValueError("Les pièces doivent être des entiers strictement "
                         "positifs.")

    rendu = []
    reste = montant
    for piece in sorted(pieces, reverse=True):
        nombre, reste = divmod(reste, piece)
        rendu.extend([piece] * nombre)
    return rendu if reste == 0 else None


if __name__ == "__main__":
    systeme_euro = [1, 2, 5, 10, 20, 50, 100, 200]  # En centimes.
    print(rendu_monnaie(87, systeme_euro))  # [50, 20, 10, 5, 2]
    print(rendu_monnaie(6, [3, 4]))        # None, malgré la solution 3 + 3.
