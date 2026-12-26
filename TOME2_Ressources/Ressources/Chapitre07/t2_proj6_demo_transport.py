from t2_proj6_graphes import GrapheOrientePondere, parcours_largeur, parcours_profondeur, dijkstra

def construire_reseau_transport() -> GrapheOrientePondere:
    """Construit un réseau de transport orienté pondéré avec quelques
    stations. Les poids représentent des temps de trajet moyens (en
    minutes)."""
    g = GrapheOrientePondere()
    # Stations : A, B, C, D, E, F
    g.ajouter_arete("A", "B", 5.0)   # A -> B : 5 min
    g.ajouter_arete("A", "C", 10.0)  # A -> C : 10 min
    g.ajouter_arete("B", "C", 3.0)   # B -> C : 3 min
    g.ajouter_arete("B", "D", 7.0)   # B -> D : 7 min
    g.ajouter_arete("C", "D", 4.0)   # C -> D : 4 min
    g.ajouter_arete("C", "E", 8.0)   # C -> E : 8 min
    g.ajouter_arete("D", "F", 6.0)   # D -> F : 6 min
    g.ajouter_arete("E", "F", 5.0)   # E -> F : 5 min
    return g

def demo_reseau_transport() -> None:
    g = construire_reseau_transport()
    source = "A"
    # Parcours en largeur et en profondeur
    ordre_bfs = parcours_largeur(g, source)
    ordre_dfs = parcours_profondeur(g, source)
    print("Ordre de visite BFS à partir de A :", ordre_bfs)
    print("Ordre de visite DFS à partir de A :", ordre_dfs)
    print()
    # Distances minimales (temps de trajet) depuis A
    dist, predecesseurs = dijkstra(g, source)
    print("Distances minimales depuis A (en minutes) :")
    for sommet in sorted(dist.keys()):
        print(f"  A -> {sommet} : {dist[sommet]:.1f} min")

if __name__ == "__main__":
    demo_reseau_transport()
