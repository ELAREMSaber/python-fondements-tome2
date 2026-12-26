"""Script 1.42 : Comptage récursif d'occurrences dans une liste imbriquée."""

def compter_occurrences_imbriquees(cible, structure):
    """
    Compte le nombre total d'occurrences de 'cible' dans une liste
    potentiellement imbriquée.
    """
    total = 0
    for element in structure:
        if isinstance(element, list):
            # Appel récursif sur une sous-liste
            total += compter_occurrences_imbriquees(cible, element)
        else:
            total += 1 if element == cible else 0
    return total


if __name__ == "__main__":
    # Exemples d'utilisation
    print(compter_occurrences_imbriquees(3, [1, 3, 2, 3, 4]))  # 2
    print(compter_occurrences_imbriquees('a', ['a', ['b', 'a'], 'c']))  # 2
    print(compter_occurrences_imbriquees(0, [0, [1, [0, 2], 3], [4, 0]]))  # 3
    print(compter_occurrences_imbriquees(5, []))  # 0
