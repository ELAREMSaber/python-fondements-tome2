"""Script 1.52 : Longueur optimale par recherche dichotomique des fins minimales."""

from bisect import bisect_left

def longueur_sous_sequence_croissante(donnees):
    """Calcule seulement la longueur, en O(n log n) au pire."""
    fins_minimales = []
    for valeur in donnees:
        # Première fin >= valeur : l'égalité n'allonge pas la sous-séquence.
        position = bisect_left(fins_minimales, valeur)
        if position == len(fins_minimales):
            fins_minimales.append(valeur)
        else:
            fins_minimales[position] = valeur
    return len(fins_minimales)


if __name__ == "__main__":
    donnees = [10, 9, 2, 5, 3, 7, 101, 18]
    print(longueur_sous_sequence_croissante(donnees))  # 4
