"""Script 1.36 : Calcul récursif naïf de Fibonacci."""

def fibonacci_naif(n):
    """Renvoie F(n) pour un entier naturel n, sans mémorisation."""
    if n == 0:
        return 0
    elif n == 1:
        return 1
    return fibonacci_naif(n - 1) + fibonacci_naif(n - 2)
