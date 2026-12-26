"""Script 1.57 : Coût minimal en conservant une seule ligne."""

def cout_chemin_minimal_1d(grille):
    """
    Calcul du coût minimal avec mémoire O(n).
    Ne conserve ni le chemin ni les décisions permettant de le reconstruire.
    """
    m = len(grille)
    n = len(grille[0]) if m > 0 else 0
    if m == 0 or n == 0:
        raise ValueError("La grille doit être non vide.")
    if any(len(ligne) != n for ligne in grille):
        raise ValueError("La grille doit être rectangulaire.")

    couts = [0]*n
    # Initialisation première ligne
    couts[0] = grille[0][0]
    for j in range(1, n):
        couts[j] = couts[j-1] + grille[0][j]
    # Lignes suivantes
    for i in range(1, m):
        couts[0] = couts[0] + grille[i][0]  # ne peut venir que du haut
        for j in range(1, n):
            # Minimum des coûts en haut et à gauche.
            couts[j] = grille[i][j] + min(couts[j], couts[j-1])
    return couts[-1]
