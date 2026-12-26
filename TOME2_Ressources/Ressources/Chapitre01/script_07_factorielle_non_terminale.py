"""Script 1.7 : Factorielle récursive non terminale."""

def factorielle(n):
    """Renvoie n! pour un entier naturel n."""
    if n == 0:
        return 1
    # La multiplication par n reste à effectuer après l'appel récursif.
    return n * factorielle(n - 1)


if __name__ == "__main__":
    print(factorielle(5))  # 120
