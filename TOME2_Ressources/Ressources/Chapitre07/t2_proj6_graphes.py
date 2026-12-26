from typing import Any
from collections import deque
from math import isfinite
from structures_avancees import FilePriorite  # Projet 5

class GrapheOrientePondere:
    """Graphe orienté pondéré représenté par un dictionnaire d'adjacence.
    Pour chaque sommet u, self._adj[u] est une liste de couples (v,
    poids), où v est un successeur de u et 'poids' représente par
    exemple un temps de trajet en minutes."""

    def __init__(self) -> None:
        self._adj: dict[Any, list[tuple[Any, float]]] = {}

    def ajouter_sommet(self, s: Any) -> None:
        """Ajoute un sommet, y compris sans aucune liaison."""
        self._adj.setdefault(s, [])

    def ajouter_arete(self, u: Any, v: Any, poids: float) -> None:
        """Ajoute un arc u -> v de poids donné. Si les sommets
        n'existent pas encore, ils sont créés implicitement."""
        if not isfinite(poids) or poids < 0:
            raise ValueError("Les poids doivent être finis et non négatifs.")
        self._adj.setdefault(u, []).append((v, poids))
        # assure la présence de v dans le dictionnaire
        self._adj.setdefault(v, [])

    def voisins(self, s: Any) -> list[tuple[Any, float]]:
        """Renvoie une copie de la liste des successeurs (voisin, poids)
        de s."""
        return list(self._adj.get(s, []))

    def sommets(self) -> list[Any]:
        """Renvoie la liste de tous les sommets du graphe."""
        return list(self._adj.keys())

def parcours_largeur(graphe: GrapheOrientePondere, source: Any) -> list[Any]:
    """Parcours en largeur (BFS) à partir de la source. Renvoie la liste
    des sommets dans l'ordre de visite."""
    if source not in graphe.sommets():
        raise KeyError(f"Sommet source absent du graphe : {source}")
    visites = set()
    ordre: list[Any] = []
    file = deque([source])
    visites.add(source)
    while file:
        u = file.popleft()
        ordre.append(u)
        for v, _ in graphe.voisins(u):
            if v not in visites:
                visites.add(v)
                file.append(v)
    return ordre

def parcours_profondeur(graphe: GrapheOrientePondere, source: Any) -> list[Any]:
    """Parcours en profondeur (DFS) à partir de la source. Version
    récursive simple, renvoyant l'ordre de visite."""
    if source not in graphe.sommets():
        raise KeyError(f"Sommet source absent du graphe : {source}")
    visites = set()
    ordre: list[Any] = []

    def visiter(u: Any) -> None:
        visites.add(u)
        ordre.append(u)
        for v, _ in graphe.voisins(u):
            if v not in visites:
                visiter(v)
    visiter(source)
    return ordre

def dijkstra(graphe: GrapheOrientePondere, source: Any) -> tuple[
    dict[Any, float], dict[Any, Any]]:
    """Algorithme de Dijkstra pour des poids non négatifs. Calcule la
    distance minimale (somme des poids) entre 'source' et l'ensemble
    des autres sommets du graphe. Renvoie un dictionnaire {sommet:
    distance} et un dictionnaire des prédécesseurs."""
    # Initialisation des distances à +infini
    dist: dict[Any,
        float] = {sommet: float("inf") for sommet in graphe.sommets()}
    if source not in dist:
        raise KeyError(f"Sommet source absent du graphe : {source}")
    dist[source] = 0.0
    predecesseurs = {source: source}
    fp = FilePriorite()
    fp.inserer(0.0, source)
    visites = set()
    while not fp.est_vide():
        d_u, u = fp.extraire_min()
        # Si u a déjà été traité, on saute
        if u in visites:
            continue
        visites.add(u)
        # Relaxation des arcs sortants de u
        for v, poids in graphe.voisins(u):
            if v in visites:
                continue
            nouvelle_dist = d_u + poids
            if not isfinite(nouvelle_dist):
                raise OverflowError(
                    "La somme des poids dépasse la plage représentable.")
            if nouvelle_dist < dist[v]:
                dist[v] = nouvelle_dist
                predecesseurs[v] = u
                fp.inserer(nouvelle_dist, v)
    return dist, predecesseurs
