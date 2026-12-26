"""Script 1.37 : Réutilisation de la mémoïsation avec un cache partagé."""

from script_06_fibonacci_memoisation import fibonacci_memo


if __name__ == "__main__":
    memo = {}
    for n in (10, 20, 25):
        nombre_avant = len(memo)
        valeur = fibonacci_memo(n, memo)
        print(n, valeur, len(memo) - nombre_avant)
