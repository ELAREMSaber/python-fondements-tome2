"""Script 1.4 : Exemple volontairement incorrect : absence de cas de base."""

def recursion_infinie(n):
    """Exemple volontairement incorrect : aucun cas de base."""
    print(f"Niveau d'appel : {n}")
    recursion_infinie(n + 1)

# Décommenter cet appel provoque une RecursionError.
# recursion_infinie(1)
