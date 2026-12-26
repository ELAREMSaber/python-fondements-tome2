"""Script 1.65 : Recherche d'un chemin dans un labyrinthe par retour sur trace."""

def trouver_chemin(labyrinthe, depart, arrivee):
    """
    Recherche un chemin entre depart et arrivee dans un labyrinthe.

    Une case libre vaut 0, un mur vaut 1.
    Les déplacements autorisés sont : haut, bas, gauche et droite.
    """
    if not labyrinthe or not labyrinthe[0]:
        raise ValueError("Le labyrinthe doit être non vide.")
    nb_lignes = len(labyrinthe)
    nb_colonnes = len(labyrinthe[0])
    if any(len(ligne) != nb_colonnes for ligne in labyrinthe):
        raise ValueError("Le labyrinthe doit être rectangulaire.")
    if any(valeur not in (0, 1) for ligne in labyrinthe for valeur in ligne):
        raise ValueError("Les cases doivent valoir 0 ou 1.")
    for position in (depart, arrivee):
        if (not isinstance(position, tuple) or len(position) != 2
                or any(type(indice) is not int for indice in position)):
            raise ValueError("Une position doit être un couple d'indices "
                             "entiers.")
        ligne, colonne = position
        if not (0 <= ligne < nb_lignes and 0 <= colonne < nb_colonnes):
            raise ValueError("Le départ et l'arrivée doivent appartenir "
                             "à la grille.")
    if (labyrinthe[depart[0]][depart[1]]
            or labyrinthe[arrivee[0]][arrivee[1]]):
        return None

    chemin = []
    visites = set()

    def case_valide(ligne, colonne):
        """Vérifie si la case peut appartenir au chemin courant."""
        if ligne < 0 or ligne >= nb_lignes:
            return False

        if colonne < 0 or colonne >= nb_colonnes:
            return False

        if labyrinthe[ligne][colonne] == 1:
            return False

        if (ligne, colonne) in visites:
            return False

        return True

    def explorer(ligne, colonne):
        """Explore récursivement les chemins possibles."""
        if not case_valide(ligne, colonne):
            return False
        # Choix provisoire : la case est ajoutée au chemin.
        chemin.append((ligne, colonne))
        visites.add((ligne, colonne))

        if (ligne, colonne) == arrivee:
            return True

        deplacements = [(1, 0),   # bas
                        (-1, 0),  # haut
                        (0, 1),   # droite
                        (0, -1)]  # gauche

        for dl, dc in deplacements:
            nouvelle_ligne = ligne + dl
            nouvelle_colonne = colonne + dc

            if explorer(nouvelle_ligne, nouvelle_colonne):
                return True
        # Cette branche échoue : retirer la case du chemin courant.
        chemin.pop()
        visites.remove((ligne, colonne))

        return False

    ligne_depart, colonne_depart = depart

    if explorer(ligne_depart, colonne_depart):
        return chemin

    return None


if __name__ == "__main__":
    labyrinthe = [[0, 0, 1, 0],
                  [1, 0, 1, 0],
                  [0, 0, 0, 0],
                  [0, 1, 1, 0]]

    depart = (0, 0)
    arrivee = (3, 3)

    chemin = trouver_chemin(labyrinthe, depart, arrivee)
    print(chemin)
