"""Script 1.38 : Mesure de Fibonacci naïf et mémoïsé avec un cache initialement vide."""

from script_36_solution_fibonacci_naif import fibonacci_naif
from script_37_solution_fibonacci_memoisation import fibonacci_memo

from timeit import repeat


if __name__ == "__main__":
    for n in (10, 20, 25):
        assert fibonacci_naif(n) == fibonacci_memo(n)
        duree_naive = min(repeat(lambda: fibonacci_naif(n),
                                 repeat=3, number=1))
        # L'appel sans dictionnaire crée un cache neuf à chaque mesure.
        duree_memo = min(repeat(lambda: fibonacci_memo(n),
                                repeat=3, number=10)) / 10
        print(f"n={n:2d} : naïve={duree_naive:.3e} s, "
              f"mémoïsation={duree_memo:.3e} s")
