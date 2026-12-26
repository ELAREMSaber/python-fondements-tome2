"""Script 1.10 : Solution récursive des Tours de Hanoï."""

def hanoi(n, source, auxiliaire, cible):
    """
    Résout le problème des Tours de Hanoï pour n disques.

    Paramètres :
        n (int) : Nombre entier naturel de disques à déplacer.
        source (str) : Tige de départ.
        auxiliaire (str) : Tige intermédiaire.
        cible (str) : Tige d'arrivée.
    """
    if n > 0:
        # Étape 1 : déplacer n-1 disques de la source à l'auxiliaire
        hanoi(n - 1, source, cible, auxiliaire)
        # Étape 2 : déplacer le plus grand disque vers la cible
        print(f"Déplacer le disque {n} de {source} vers {cible}")
        # Étape 3 : déplacer n-1 disques de l'auxiliaire vers la cible
        hanoi(n - 1, auxiliaire, source, cible)


if __name__ == "__main__":
    # Exemple d'utilisation : 3 disques
    hanoi(3, "A", "B", "C")
