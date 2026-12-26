"""Script 1.22 : Exemple de mémoïsation pour la suite de Fibonacci."""

from functools import lru_cache

@lru_cache(maxsize=None)
def fibonacci_cache(n):
    """Renvoie F(n), avec F(0) = 0 et F(1) = 1, pour n entier >= 0."""
    if n <= 1:
        return n
    return fibonacci_cache(n-1) + fibonacci_cache(n-2)


if __name__ == "__main__":
    print(fibonacci_cache(100))
