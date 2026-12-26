"""Script 1.56 : Chemin de coût minimal et reconstruction par prédécesseurs."""

def cout_chemin_minimal(grille, afficher_etapes=False):
    """
    Calcule le coût minimal et reconstruit un chemin optimal
    dans 'grille', liste rectangulaire non vide de coûts réels finis.
    Déplacements autorisés : droite (j+1) ou bas (i+1).
    Retourne (cout_min, chemin) où 'chemin' est une liste de coordonnées.
    """
    m = len(grille)
    n = len(grille[0]) if m > 0 else 0
    if m == 0 or n == 0:
        raise ValueError("La grille doit être non vide.")
    if any(len(ligne) != n for ligne in grille):
        raise ValueError("La grille doit être rectangulaire.")
    # Table des coûts et prédécesseurs
    table = [[0]*n for _ in range(m)]
    precedents = [[None]*n for _ in range(m)]  # Parent : (i-1,j) ou (i,j-1).
    # Initialisation (0,0)
    table[0][0] = grille[0][0]
    precedents[0][0] = None
    # Première ligne : on ne peut venir que de la gauche
    for j in range(1, n):
        table[0][j] = table[0][j-1] + grille[0][j]
        precedents[0][j] = (0, j-1)
    # Première colonne : on ne peut venir que du haut
    for i in range(1, m):
        table[i][0] = table[i-1][0] + grille[i][0]
        precedents[i][0] = (i-1, 0)
    # Remplissage général
    for i in range(1, m):
        for j in range(1, n):
            # Choix optimal : min(haut, gauche)
            if table[i-1][j] <= table[i][j-1]:
                table[i][j] = grille[i][j] + table[i-1][j]
                precedents[i][j] = (i-1, j)
            else:
                table[i][j] = grille[i][j] + table[i][j-1]
                precedents[i][j] = (i, j-1)

    if afficher_etapes:
        print("Table des coûts (coûts minimaux accumulés) :")
        for ligne in table:
            print(ligne)
    # Reconstruction d'un chemin optimal en partant de (m-1,n-1)
    chemin = []
    position = (m - 1, n - 1)
    while position is not None:
        chemin.append(position)
        i, j = position
        position = precedents[i][j]
    chemin.reverse()

    return table[m-1][n-1], chemin


# Exemple d'utilisation
if __name__ == "__main__":
    grille = [[1, 3, 1, 2],
              [1, 5, 1, 3],
              [4, 2, 1, 1]]
    cout, chemin = cout_chemin_minimal(grille, afficher_etapes=True)
    print("Coût minimal :", cout)
    print("Chemin optimal :", chemin)
