"""Script 1.5 : Implémentation récursive naïve de la suite de Fibonacci."""

def fibonacci(n):
    """Renvoie F(n), avec F(0) = 0 et F(1) = 1, pour n entier >= 0."""
    if n <= 1:  # Cas de base
        return n
    # Cas récursif : chaque terme dépend des deux précédents
    return fibonacci(n - 1) + fibonacci(n - 2)
