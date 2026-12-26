"""Script 1.41 : Algorithme d'Euclide récursif pour le PGCD."""

def pgcd(a, b):
    """Renvoie le PGCD non négatif de deux entiers ; pgcd(0, 0) = 0."""
    a, b = abs(a), abs(b)
    # Cas de base : si b est nul, a est le PGCD
    if b == 0:
        return a  # a est déjà positif ou nul
    # Cas récursif : appliquer l'algorithme sur (b, a % b)
    return pgcd(b, a % b)


if __name__ == "__main__":
    # Exemples d'utilisation
    print(pgcd(48, 18))  # 6
    print(pgcd(270, 192)) # 6
    print(pgcd(17, 13))  # 1
    print(pgcd(-48, 18))  # 6
    print(pgcd(0, 0))     # 0, par convention
