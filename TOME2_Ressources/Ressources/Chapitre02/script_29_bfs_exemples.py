"""Script 2.29 : Chemins accessibles, composantes séparées et identifiant None."""

from script_28_bfs_plus_court_chemin import plus_court_chemin_largeur


if __name__ == "__main__":
    graphe = {"A": ["B", "C"], "B": ["A", "D"], "C": ["A", "F"],
              "D": ["B"], "F": ["C"], "Z": []}
    print(plus_court_chemin_largeur(graphe, "A", "F"))
    print(plus_court_chemin_largeur(graphe, "A", "Z"))
    print(plus_court_chemin_largeur(graphe, "A", "A"))
    print(plus_court_chemin_largeur(graphe, "A", "absent"))
    print(plus_court_chemin_largeur({None: ["A"], "A": []}, None, "A"))
