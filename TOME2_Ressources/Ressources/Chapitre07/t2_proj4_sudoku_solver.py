"""
Projet 4 : Solveur de Sudoku par recherche et backtracking.

Ce script lit une grille de Sudoku depuis un fichier texte, représente
la grille sous forme de liste de listes, puis applique un algorithme
de retour sur trace pour la résoudre.
"""

from __future__ import annotations


Grille = list[list[int]]  # alias de type pour une grille 9x9


def lire_grille_depuis_fichier(chemin: str) -> Grille:
    """
    Lit une grille de Sudoku dans un fichier texte. Chaque ligne doit
    contenir 9 entiers séparés par des espaces. La valeur 0 représente
    une case vide.
    """
    grille: Grille = []
    with open(chemin, "r", encoding="utf-8") as f:
        for ligne in f:
            ligne = ligne.strip()
            if not ligne:
                continue
            valeurs = [int(x) for x in ligne.split()]
            if len(valeurs) != 9:
                raise ValueError("Chaque ligne doit contenir exactement 9 entiers.")
            if any(valeur < 0 or valeur > 9 for valeur in valeurs):
                raise ValueError(
                    "Les valeurs de la grille doivent être "
                    "comprises entre 0 et 9."
                )
            grille.append(valeurs)

    if len(grille) != 9:
        raise ValueError("La grille doit contenir exactement 9 lignes.")
    return grille


def afficher_grille(grille: Grille) -> None:
    """
    Affiche la grille de Sudoku dans la console, avec des séparateurs
    visuels entre les blocs 3x3.
    """
    for i, ligne in enumerate(grille):
        if i % 3 == 0 and i != 0:
            print("-" * 21)
        for j, val in enumerate(ligne):
            if j % 3 == 0 and j != 0:
                print("|", end=" ")
            if val == 0:
                print(".", end=" ")
            else:
                print(val, end=" ")
        print()
    print()


def trouver_case_vide(grille: Grille) -> tuple[int, int] | None:
    """
    Recherche la prochaine case vide (valeur 0) dans la grille.
    Retourne un couple (i, j) ou None si la grille est complète.
    """
    for i in range(9):
        for j in range(9):
            if grille[i][j] == 0:
                return i, j
    return None


def est_valide(grille: Grille, ligne: int, colonne: int, valeur: int) -> bool:
    """
    Vérifie si l'on peut placer 'valeur' en position (ligne, colonne)
    sans violer les contraintes de Sudoku.
    """

    # Vérification de la ligne
    if valeur in grille[ligne]:
        return False

    # Vérification de la colonne
    for i in range(9):
        if grille[i][colonne] == valeur:
            return False

    # Vérification du bloc 3x3
    debut_ligne = (ligne // 3) * 3
    debut_colonne = (colonne // 3) * 3
    for i in range(debut_ligne, debut_ligne + 3):
        for j in range(debut_colonne, debut_colonne + 3):
            if grille[i][j] == valeur:
                return False

    return True


def grille_est_coherente(grille: Grille) -> bool:
    """Vérifie le format 9x9 et la cohérence des valeurs déjà placées."""
    if not isinstance(grille, list) or len(grille) != 9:
        return False
    if any(not isinstance(ligne, list) or len(ligne) != 9 for ligne in grille):
        return False
    if len({id(ligne) for ligne in grille}) != 9:
        return False
    if any(type(v) is not int or not 0 <= v <= 9
           for ligne in grille for v in ligne):
        return False
    for ligne in range(9):
        for colonne in range(9):
            valeur = grille[ligne][colonne]
            if valeur == 0:
                continue

            # On retire temporairement la valeur pour réutiliser est_valide.
            grille[ligne][colonne] = 0
            valide = est_valide(grille, ligne, colonne, valeur)
            grille[ligne][colonne] = valeur

            if not valide:
                return False
    return True


def _resoudre_sudoku_rec(grille: Grille) -> bool:
    """Cœur récursif du solveur, appelé après validation de la grille."""
    case = trouver_case_vide(grille)
    if case is None:
        return True

    ligne, colonne = case

    for valeur in range(1, 10):
        if est_valide(grille, ligne, colonne, valeur):
            grille[ligne][colonne] = valeur
            if _resoudre_sudoku_rec(grille):
                return True
            grille[ligne][colonne] = 0

    return False


def resoudre_sudoku(grille: Grille) -> bool:
    """
    Valide la grille initiale puis tente de la résoudre par backtracking.
    Retourne True si une solution est trouvée, False sinon.
    """
    if not grille_est_coherente(grille):
        return False
    return _resoudre_sudoku_rec(grille)


def main() -> None:
    """
    Point d'entrée principal : lecture d'une grille, affichage,
    résolution par backtracking, affichage de la solution.
    """
    chemin_grille = "grille_sudoku.txt"  # à adapter
    grille = lire_grille_depuis_fichier(chemin_grille)

    print("Grille initiale :")
    afficher_grille(grille)

    if resoudre_sudoku(grille):
        print("Solution trouvée :")
        afficher_grille(grille)
    else:
        print("Aucune solution n'a été trouvée.")


if __name__ == "__main__":
    main()
