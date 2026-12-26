"""Script 1.23 : Nombre de chemins dans une grille par tabulation."""

def nombre_chemins(m, n):
    """Calcule le nombre de chemins dans une grille m x n."""
    if m <= 0 or n <= 0:
        return 0
    # table[i][j] contient le nombre de chemins vers la case (i, j).
    table = [[0 for _ in range(n)] for _ in range(m)]
    # Première colonne : un seul chemin, uniquement vers le bas.
    for i in range(m):
        table[i][0] = 1
    # Première ligne : un seul chemin, uniquement vers la droite.
    for j in range(n):
        table[0][j] = 1
    # Remplissage progressif de la table.
    for i in range(1, m):
        for j in range(1, n):
            table[i][j] = table[i - 1][j] + table[i][j - 1]

    return table[m - 1][n - 1]


if __name__ == "__main__":
    print(nombre_chemins(3, 4))  # 10
