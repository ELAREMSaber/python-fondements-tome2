"""Script 1.54 : Découpe de tige par mémoïsation."""

from functools import lru_cache
from math import isfinite

def decoupe_tige_memo(prix, n):
    """
    Calcule le revenu maximal R(n) et reconstruit une découpe optimale.
    - prix[i] : prix d'une longueur i (i >= 1)
    - n         : longueur totale de la tige
    Retourne (revenu_max, decoupe) où decoupe est une liste de longueurs.
    """
    if type(n) is not int or n < 0:
        raise ValueError("La longueur doit être un entier naturel.")
    if n > 0 and len(prix) <= n:
        raise ValueError("Un prix doit être fourni pour chaque longueur de "
                         "1 à n.")
    for i in range(1, n + 1):
        if type(prix[i]) not in (int, float):
            raise TypeError("Chaque prix doit être de type int ou float.")
        if type(prix[i]) is float and not isfinite(prix[i]):
            raise ValueError("Les prix flottants doivent être finis.")
    # Tableau pour reconstituer une solution (premier tronçon choisi en n)
    premiere_coupe = [0] * (n + 1)

    @lru_cache(maxsize=None)
    def revenu_optimal(k):
        if k == 0:
            return 0
        meilleur = float('-inf')
        longueur_choisie = 0
        # Essai de toutes les premières coupes possibles i
        for i in range(1, k + 1):
            prix_i = prix[i]
            valeur = prix_i + revenu_optimal(k - i)
            if type(valeur) is float and not isfinite(valeur):
                raise OverflowError("Un revenu dépasse la plage des "
                                    "flottants.")
            if valeur > meilleur:
                meilleur, longueur_choisie = valeur, i
        premiere_coupe[k] = longueur_choisie
        return meilleur

    revenu = revenu_optimal(n)
    # Reconstruction d'une découpe optimale à partir de premiere_coupe
    decoupe = []
    k = n
    while k > 0:
        i = premiere_coupe[k]
        decoupe.append(i)
        k -= i

    return revenu, decoupe


if __name__ == "__main__":
    # Exemple d'utilisation
    # Indexation pratique : prix[0] inutilisé, prix[i] = prix de longueur i
    prix = [0, 1, 5, 8, 9, 10, 17, 17, 20]  # jusqu'à 8
    revenu, decoupe = decoupe_tige_memo(prix, 8)
    print("Revenu maximal (descendante) :", revenu)
    print("Découpe optimale :", decoupe)
