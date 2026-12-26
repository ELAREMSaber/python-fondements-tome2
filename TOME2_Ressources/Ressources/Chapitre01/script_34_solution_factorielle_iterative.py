"""Script 1.34 : Calcul itératif de la factorielle."""

def factorielle_iterative(n):
    """Renvoie n! ; n doit être un entier naturel."""
    if type(n) is not int:
        raise TypeError("n doit être un entier.")
    if n < 0:
        raise ValueError("n doit être positif ou nul.")
    resultat = 1
    for i in range(2, n + 1):
        resultat *= i
    return resultat
