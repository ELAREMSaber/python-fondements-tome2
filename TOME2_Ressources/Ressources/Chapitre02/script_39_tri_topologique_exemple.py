"""Script 2.39 : Planification de deux branches et vérification des contraintes."""

from script_38_topo_kahn_heap import tri_topologique_kahn


if __name__ == "__main__":
    graphe = {"Spécification": ["Conception"],
              "Conception": ["Construction"],
              "Construction": ["Tests"],
              "Tests": ["Intégration"],
              "Données": ["Apprentissage"],
              "Apprentissage": ["Évaluation"],
              "Évaluation": ["Intégration"],
              "Intégration": ["Déploiement"],
              "Déploiement": []}
    ordre = tri_topologique_kahn(graphe)
    positions = {tache: indice for indice, tache in enumerate(ordre)}
    assert all(positions[source] < positions[cible]
               for source, voisins in graphe.items() for cible in voisins)
    print(" -> ".join(ordre))
