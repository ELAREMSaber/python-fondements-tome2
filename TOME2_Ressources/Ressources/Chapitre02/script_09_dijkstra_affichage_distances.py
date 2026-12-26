"""Script 2.9 : Distances minimales depuis le sommet A."""

from script_08_dijkstra_python import dijkstra, graphe_dijkstra


if __name__ == "__main__":
    distances, predecesseurs = dijkstra(graphe_dijkstra, "A")
    print(distances)
