"""Script 1.2 : Décompte récursif."""

def decompte(n):
    """Affiche un décompte pour un entier naturel n."""
    if n <= 0:  # Cas de base
        print("Décollage !")
    else:
        print(n)
        decompte(n - 1)  # Appel récursif


if __name__ == "__main__":
    # Exemple d'utilisation
    decompte(5)
