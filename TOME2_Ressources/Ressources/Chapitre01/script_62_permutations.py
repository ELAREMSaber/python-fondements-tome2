"""Script 1.62 : Génération de permutations par retour sur trace."""

def generer_permutations(elements):
    """Génère toutes les permutations d'une liste d'éléments distincts."""
    permutations = []
    solution = []
    utilises = [False] * len(elements)

    def explorer():
        # Une permutation complète a été construite.
        if len(solution) == len(elements):
            permutations.append(solution.copy())
            return
        # On essaie chaque élément encore disponible.
        for i in range(len(elements)):
            if not utilises[i]:
                # Choix provisoire.
                solution.append(elements[i])
                utilises[i] = True
                # Exploration de la suite de la permutation.
                explorer()
                # Retour sur trace : annulation du choix.
                solution.pop()
                utilises[i] = False

    explorer()
    return permutations


if __name__ == "__main__":
    elements = [1, 2, 3]
    resultat = generer_permutations(elements)

    for permutation in resultat:
        print(permutation)
