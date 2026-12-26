"""Script 1.6 : Calcul de la suite de Fibonacci avec mémoïsation."""

def fibonacci_memo(n, memo=None):
    """Renvoie F(n), n entier >= 0 ; memo contient des valeurs exactes."""
    if memo is None:
        memo = {}
    # Si le résultat est déjà mémorisé, le retourner directement
    if n in memo:
        return memo[n]
    # Cas de base
    if n <= 1:
        resultat = n
    else:
        # Calcul récursif et stockage du résultat
        resultat = fibonacci_memo(n - 1, memo) + fibonacci_memo(n - 2, memo)
    memo[n] = resultat  # Mémoriser avant de retourner
    return resultat


if __name__ == "__main__":
    # Exemple d'utilisation :
    print(fibonacci_memo(10))  # 55
    print(fibonacci_memo(40))  # 102334155
