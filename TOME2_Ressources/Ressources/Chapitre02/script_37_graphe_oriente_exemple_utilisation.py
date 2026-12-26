"""Script 2.37 : Réseau fictif et vérification de l'indépendance d'une consultation."""

from script_36_graphe_oriente_dfs import GrapheOriente


if __name__ == "__main__":
    reseau = GrapheOriente()
    for source, destination in [("Alice", "Bob"),
                                ("Alice", "Claire"),
                                ("Bob", "David"),
                                ("Claire", "Emma"),
                                ("Emma", "Bob")]:
        reseau.ajouter_arc(source, destination)
    voisins = reseau.voisins("Alice")
    voisins.clear()
    assert reseau.voisins("Alice") == ["Bob", "Claire"]
    print("Voisins d'Alice :", reseau.voisins("Alice"))
    print("Profondeur :", " ".join(reseau.parcours_profondeur("Alice")))
