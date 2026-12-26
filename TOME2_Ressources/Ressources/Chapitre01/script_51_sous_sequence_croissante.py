"""Script 1.51 : Sous-séquence croissante : longueurs et reconstruction."""

def sous_sequence_croissante(donnees, afficher_etapes=False):
    """Renvoie la longueur et une plus longue sous-séquence croissante."""
    n = len(donnees)
    if n == 0:
        return 0, []
    longueurs = [1] * n
    precedents = [-1] * n
    for i in range(n):
        if afficher_etapes:
            print(f"i={i}, valeur={donnees[i]} :")
        for j in range(i):
            if donnees[j] < donnees[i] and longueurs[j] + 1 > longueurs[i]:
                longueurs[i] = longueurs[j] + 1
                precedents[i] = j
                if afficher_etapes:
                    print(f"  j={j} -> longueur={longueurs[i]}, "
                          f"précédent={precedents[i]}")
        if afficher_etapes:
            print("  Longueurs :", longueurs)

    position = max(range(n), key=lambda i: longueurs[i])
    longueur = longueurs[position]
    sous_sequence = []
    while position != -1:
        sous_sequence.append(donnees[position])
        position = precedents[position]
    sous_sequence.reverse()
    return longueur, sous_sequence


if __name__ == "__main__":
    donnees = [10, 9, 2, 5, 3, 7, 101, 18]
    longueur, sous_sequence = sous_sequence_croissante(donnees,
                                                     afficher_etapes=True)
    print("Longueur :", longueur)
    print("Une plus longue sous-séquence :", sous_sequence)
