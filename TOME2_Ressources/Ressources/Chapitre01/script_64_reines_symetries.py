"""Script 1.64 : Vérification des placements et décompte à symétrie près."""

from script_32_reines import resoudre_n_reines

def est_placement_valide(placement):
    """Vérifie qu'aucune paire de reines ne s'attaque."""
    n = len(placement)
    return (sorted(placement) == list(range(n))
            and len({i - c for i, c in enumerate(placement)}) == n
            and len({i + c for i, c in enumerate(placement)}) == n)

def transformations(placement):
    """Renvoie les huit images d'un placement par les symétries du carré."""
    n = len(placement)
    cases = {(i, c) for i, c in enumerate(placement)}
    images = []
    for _ in range(4):
        cases = {(c, n - 1 - i) for i, c in cases}           # quart de tour
        miroir = {(i, n - 1 - c) for i, c in cases}          # réflexion
        for ensemble in (cases, miroir):
            images.append(tuple(c for _, c in sorted(ensemble)))
    return images

def classes_de_symetrie(solutions):
    """Associe à chaque représentant canonique la taille de sa classe."""
    classes = {}
    for solution in solutions:
        representant = min(transformations(solution))
        classes[representant] = classes.get(representant, 0) + 1
    return classes


if __name__ == "__main__":
    for n in range(9):
        solutions = resoudre_n_reines(n)
        assert all(est_placement_valide(s) for s in solutions)
        classes = classes_de_symetrie(solutions)
        print(f"n={n} : {len(solutions):2d} solutions, {len(classes):2d} classes,"
              f" tailles {sorted(set(classes.values()))}")
