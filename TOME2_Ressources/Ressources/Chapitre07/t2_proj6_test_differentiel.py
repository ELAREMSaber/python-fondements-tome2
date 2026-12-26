import random

from t2_proj6_graphes import GrapheOrientePondere, dijkstra


def distances_par_relaxation(n_sommets: int,
    arcs: list[tuple[int, int, float]], source: int) -> dict[int, float]:
    """Oracle lent : relâche tous les arcs jusqu'à stabilité."""
    distances = {s: float("inf") for s in range(n_sommets)}
    distances[source] = 0.0
    modifie = True
    while modifie:
        modifie = False
        for u, v, poids in arcs:
            if distances[u] + poids < distances[v]:
                distances[v] = distances[u] + poids
                modifie = True
    return distances

def comparer_a_l_oracle(n_essais: int, graine: int = 2026) -> None:
    """Compare Dijkstra à l'oracle sur des graphes aléatoires."""
    generateur = random.Random(graine)
    for essai in range(n_essais):
        n = generateur.randint(1, 8)
        # Boucles, arcs parallèles et poids nuls sont admis.
        arcs = [(generateur.randrange(n), generateur.randrange(n),
            float(generateur.randint(0, 20)))
            for _ in range(generateur.randint(0, 3 * n))]
        graphe = GrapheOrientePondere()
        for sommet in range(n):
            graphe.ajouter_sommet(sommet)
        for u, v, poids in arcs:
            graphe.ajouter_arete(u, v, poids)
        source = generateur.randrange(n)
        attendu = distances_par_relaxation(n, arcs, source)
        distances, predecesseurs = dijkstra(graphe, source)
        assert distances == attendu, (essai, arcs, source)
    print(f"{n_essais} graphes aléatoires : distances identiques "
        "à l'oracle.")

if __name__ == "__main__":
    comparer_a_l_oracle(500)
