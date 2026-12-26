"""Script 1.55 : Découpe de tige par tabulation."""

from math import isfinite

def decoupe_tige_table(prix, n, afficher_etapes=False):
    """
    Version ascendante : calcule revenus[k] = revenu maximal pour longueur k.
    premiere_coupe[k] garde le premier tronçon optimal de la découpe.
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
    revenus = [0] * (n + 1)   # revenus[0] = 0
    premiere_coupe = [0] * (n + 1)

    for k in range(1, n + 1):
        meilleur = float('-inf')
        longueur_choisie = 0
        for i in range(1, k + 1):
            valeur = prix[i] + revenus[k - i]
            if type(valeur) is float and not isfinite(valeur):
                raise OverflowError("Un revenu dépasse la plage des "
                                    "flottants.")
            if valeur > meilleur:
                meilleur, longueur_choisie = valeur, i
        revenus[k], premiere_coupe[k] = meilleur, longueur_choisie
        if afficher_etapes:
            print(f"k={k:>2} | revenu={revenus[k]:>2} | "
                  f"première coupe={premiere_coupe[k]}")
    # Reconstruction
    decoupe = []
    k = n
    while k > 0:
        i = premiere_coupe[k]
        decoupe.append(i)
        k -= i
    return revenus[n], decoupe


if __name__ == "__main__":
    # Exemple d'utilisation

    prix = [0, 1, 5, 8, 9, 10, 17, 17, 20]
    revenu, decoupe = decoupe_tige_table(prix, 8, afficher_etapes=True)
    print("Revenu maximal (ascendante) :", revenu)
    print("Découpe optimale :", decoupe)
