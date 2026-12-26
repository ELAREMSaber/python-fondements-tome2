"""Script 1.8 : Factorielle sous forme récursive terminale."""

def factorielle_terminale(n, accumulateur=1):
    """Renvoie accumulateur * n! ; accumulateur entier et n entier >= 0."""
    if n == 0:
        return accumulateur
    # L'appel récursif est la dernière opération exécutée.
    return factorielle_terminale(n - 1, n * accumulateur)


if __name__ == "__main__":
    print(factorielle_terminale(5))  # 120
