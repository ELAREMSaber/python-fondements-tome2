"""Script 1.58 : Rendu glouton et rendu optimal par programmation dynamique."""

from script_50_rendu_monnaie_optimal import rendu_optimal

from math import inf

def rendu_glouton(montant, pieces, afficher_etapes=False):
    """Renvoie (nombre, rendu) ou (inf, []) si la stratégie échoue."""
    if type(montant) is not int or montant < 0:
        raise ValueError("Le montant doit être un entier naturel.")
    if any(type(p) is not int or p <= 0 for p in pieces):
        raise ValueError("Les pièces doivent être des entiers strictement "
                         "positifs.")
    combinaison = []
    reste = montant
    for piece in sorted(pieces, reverse=True):
        nombre, reste = divmod(reste, piece)
        combinaison.extend([piece] * nombre)
        if afficher_etapes and nombre:
            print(f"Prend {nombre} fois la pièce {piece}, reste = {reste}")
    if reste:
        return inf, []
    return len(combinaison), combinaison


if __name__ == "__main__":
    exemples = [("Système de l'euro", [1, 2, 5, 10, 20, 50, 100, 200], 87),
                ("Système non canonique", [1, 3, 4], 6),
                ("Échec du glouton malgré une solution", [3, 4], 6)]
    for titre, pieces, montant in exemples:
        print(titre)
        nombre_glouton, glouton = rendu_glouton(montant, pieces)
        nombre_optimal, optimal = rendu_optimal(pieces, montant)
        print("  Glouton :", nombre_glouton, glouton)
        # Ce tri porte seulement sur la présentation du résultat.
        print("  Optimal :", nombre_optimal, sorted(optimal, reverse=True))
