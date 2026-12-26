"""Script 1.24 : Nombre de chemins avec mémoire réduite."""

def nombre_chemins_memoire_reduite(m, n):
    """Calcule le nombre de chemins en conservant O(n) entiers."""
    if m <= 0 or n <= 0:
        return 0

    ligne = [1] * n

    for _ in range(1, m):
        for j in range(1, n):
            ligne[j] = ligne[j] + ligne[j - 1]

    return ligne[-1]


if __name__ == "__main__":
    print(nombre_chemins_memoire_reduite(3, 4))  # 10
