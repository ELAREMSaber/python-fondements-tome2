"""Script 1.1 : Calcul récursif de la factorielle."""

def factorielle(n):
    """Renvoie n! pour un entier naturel n."""
    if n == 0:  # Cas de base
        return 1
    # Cas récursif : on réduit le problème de taille n à n - 1
    return n * factorielle(n - 1)


if __name__ == "__main__":
    # Exemple d'utilisation
    print(factorielle(5))  # 120
