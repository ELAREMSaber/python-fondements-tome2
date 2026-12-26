"""Script 1.3 : Visualisation de la pile récursive."""

def exemple_pile(n):
    """Montre les appels en attente, pour un entier naturel n."""
    if n == 0:
        return
    print(f"Entrée au niveau {n}")
    exemple_pile(n - 1)
    print(f"Sortie du niveau {n}")


if __name__ == "__main__":
    # Exemple d'utilisation
    exemple_pile(5)
