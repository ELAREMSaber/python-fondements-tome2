"""Script 1.16 : Algorithme Quickselect en Python."""

import random

def quickselect(liste, k, generateur=None):
    """Renvoie l'élément de rang k, de 1 à len(liste), sans trier."""
    if type(k) is not int:
        raise TypeError("Le rang k doit être un entier.")
    if not 1 <= k <= len(liste):
        raise ValueError("Le rang doit vérifier 1 <= k <= len(liste).")
    if generateur is None:
        generateur = random.Random()
    if len(liste) == 1:
        return liste[0]

    pivot = generateur.choice(liste)
    plus_petits = [x for x in liste if x < pivot]
    egaux = [x for x in liste if x == pivot]
    plus_grands = [x for x in liste if x > pivot]

    if k <= len(plus_petits):
        return quickselect(plus_petits, k, generateur)
    if k <= len(plus_petits) + len(egaux):
        return pivot
    rang = k - len(plus_petits) - len(egaux)
    return quickselect(plus_grands, rang, generateur)


if __name__ == "__main__":
    donnees = [7, 2, 1, 6, 8, 5, 3, 4, -10]
    generateur = random.Random(42)
    print(quickselect(donnees, 3, generateur))  # 2
