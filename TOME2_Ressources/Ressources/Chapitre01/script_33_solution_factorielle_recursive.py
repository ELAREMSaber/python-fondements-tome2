"""Script 1.33 : Calcul récursif de la factorielle."""

def factorielle_recursive(n):
    """Renvoie n! ; n doit être un entier naturel."""
    if type(n) is not int:
        raise TypeError("n doit être un entier.")
    if n < 0:
        raise ValueError("n doit être positif ou nul.")
    if n <= 1:
        return 1
    return n * factorielle_recursive(n - 1)
