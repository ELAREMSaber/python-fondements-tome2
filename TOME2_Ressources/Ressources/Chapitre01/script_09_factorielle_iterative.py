"""Script 1.9 : Version itérative de la factorielle."""

def factorielle_iterative(n):
    """Renvoie n! pour un entier naturel n, sans récursion."""
    resultat = 1

    for k in range(2, n + 1):
        resultat *= k

    return resultat


if __name__ == "__main__":
    print(factorielle_iterative(5))  # 120
