"""Script 1.32 : Résolution du problème des n reines par retour sur trace."""

def resoudre_n_reines(n):
    """Retourne toutes les solutions du problème des n reines."""
    if type(n) is not int or n < 0:
        raise ValueError("n doit être un entier naturel.")

    solutions = []

    colonnes_occupees = set()
    diagonales_1 = set()  # Diagonales ligne - colonne
    diagonales_2 = set()  # Diagonales ligne + colonne

    placement = []

    def est_valide(ligne, colonne):
        """Vérifie si une reine peut être placée en (ligne, colonne)."""
        if colonne in colonnes_occupees:
            return False
        if ligne - colonne in diagonales_1:
            return False
        if ligne + colonne in diagonales_2:
            return False
        return True

    def placer(ligne):
        """Place récursivement une reine à partir de la ligne donnée."""
        if ligne == n:
            solutions.append(placement.copy())
            return

        for colonne in range(n):
            if est_valide(ligne, colonne):
                # Choix provisoire.
                placement.append(colonne)
                colonnes_occupees.add(colonne)
                diagonales_1.add(ligne - colonne)
                diagonales_2.add(ligne + colonne)
                # Exploration de la ligne suivante.
                placer(ligne + 1)
                # Retour sur trace : annulation du choix.
                placement.pop()
                colonnes_occupees.remove(colonne)
                diagonales_1.remove(ligne - colonne)
                diagonales_2.remove(ligne + colonne)

    placer(0)
    return solutions

def afficher_solution(solution):
    """Affiche une solution sous forme d'échiquier."""
    n = len(solution)

    for colonne_reine in solution:
        ligne = []

        for colonne in range(n):
            if colonne == colonne_reine:
                ligne.append("R")
            else:
                ligne.append(".")

        print(" ".join(ligne))


if __name__ == "__main__":
    solutions = resoudre_n_reines(4)

    print(f"Nombre de solutions : {len(solutions)}")
    afficher_solution(solutions[0])
