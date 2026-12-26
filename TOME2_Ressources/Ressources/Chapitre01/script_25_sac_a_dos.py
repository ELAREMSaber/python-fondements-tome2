"""Script 1.25 : Solution par tabulation du problème du sac à dos."""

from math import isfinite

def sac_a_dos(capacite, poids, valeurs):
    """Renvoie la valeur maximale d'un sac à dos 0-1 à poids entiers > 0."""
    verifier_sac_a_dos(capacite, poids, valeurs)
    n = len(poids)
    table = [[0] * (capacite + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        for place in range(capacite + 1):
            # Ne pas prendre l'objet i - 1.
            table[i][place] = table[i - 1][place]
            if poids[i - 1] <= place:
                avec_objet = valeurs[i - 1]
                avec_objet += table[i - 1][place - poids[i - 1]]
                if type(avec_objet) is float and not isfinite(avec_objet):
                    raise OverflowError("Une somme dépasse la plage des "
                                        "flottants.")
                table[i][place] = max(table[i][place], avec_objet)
    return table[n][capacite]

def verifier_sac_a_dos(capacite, poids, valeurs):
    """Vérifie le contrat des données avant la tabulation."""
    if type(capacite) is not int or capacite < 0:
        raise ValueError("La capacité doit être un entier naturel.")
    if len(poids) != len(valeurs):
        raise ValueError("Chaque poids doit avoir une valeur associée.")
    if any(type(p) is not int or p <= 0 for p in poids):
        raise ValueError("Les poids doivent être des entiers strictement "
                         "positifs.")
    for valeur in valeurs:
        if type(valeur) not in (int, float):
            raise TypeError("Chaque valeur doit être de type int ou float.")
        if type(valeur) is float and not isfinite(valeur):
            raise ValueError("Les valeurs flottantes doivent être finies.")


if __name__ == "__main__":
    print(sac_a_dos(5, [2, 3, 4], [3, 4, 5]))  # 7
