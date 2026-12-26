"""Script 1.35 : Comparaison des factorielles récursive et itérative."""

from script_33_solution_factorielle_recursive import factorielle_recursive
from script_34_solution_factorielle_iterative import factorielle_iterative

from timeit import repeat


if __name__ == "__main__":
    for n in (10, 50, 100, 200):
        attendu = factorielle_iterative(n)
        assert factorielle_recursive(n) == attendu
        mesures = []
        for fonction in (factorielle_recursive, factorielle_iterative):
            duree = min(repeat(lambda: fonction(n), repeat=5, number=100))
            mesures.append(duree / 100)
        print(f"n={n:3d} : récursive={mesures[0]:.3e} s, "
              f"itérative={mesures[1]:.3e} s")
