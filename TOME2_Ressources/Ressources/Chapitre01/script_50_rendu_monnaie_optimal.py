"""Script 1.50 : Rendu de monnaie par programmation dynamique ascendante."""

from math import inf

def rendu_optimal(pieces, montant, afficher_etapes=False):
    """Renvoie (nombre minimal, combinaison), ou (inf, []) si impossible."""
    if type(montant) is not int or montant < 0:
        raise ValueError("Le montant doit être un entier naturel.")
    if any(type(p) is not int or p <= 0 for p in pieces):
        raise ValueError("Les pièces doivent être des entiers strictement "
                         "positifs.")
    minimums = [inf] * (montant + 1)
    derniere_piece = [-1] * (montant + 1)
    minimums[0] = 0

    for somme in range(1, montant + 1):
        for piece in pieces:
            if (piece <= somme
                    and minimums[somme - piece] + 1 < minimums[somme]):
                minimums[somme] = minimums[somme - piece] + 1
                derniere_piece[somme] = piece
        if afficher_etapes:
            print(f"s={somme:>2} : minimum={minimums[somme]}, "
                  f"dernière pièce={derniere_piece[somme]}")

    if minimums[montant] == inf:
        return inf, []
    combinaison = []
    reste = montant
    while reste > 0:
        piece = derniere_piece[reste]
        combinaison.append(piece)
        reste -= piece
    return minimums[montant], combinaison


if __name__ == "__main__":
    pieces = [1, 3, 4]
    montant = 6
    nombre, combinaison = rendu_optimal(pieces, montant, afficher_etapes=True)
    print(f"Nombre minimal de pièces pour {montant} : {nombre}")
    print("Une combinaison optimale :", combinaison)
