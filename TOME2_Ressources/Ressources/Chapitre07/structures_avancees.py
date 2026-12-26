"""
Projet 5 : Bibliothèque de structures de données avancées.

Contenu principal :
    - classe TasBinaire (min-tas) ;
    - classe FilePriorite basée sur TasBinaire ;
    - classe GrapheOriente (liste d'adjacence).
"""

from typing import Any
from math import isfinite


class TasBinaire:
    """Min-tas simple stocké dans une liste Python."""

    def __init__(self) -> None:
        self._donnees: list[tuple[float, Any]] = []

    def est_vide(self) -> bool:
        return len(self._donnees) == 0

    def inserer(self, priorite: float, valeur: Any) -> None:
        """Ajoute un élément (priorite, valeur) dans le tas."""
        if not isfinite(priorite):
            raise ValueError("La priorité doit être un nombre fini.")
        self._donnees.append((priorite, valeur))
        self._remonter(len(self._donnees) - 1)

    def peek(self) -> tuple[float, Any]:
        """Renvoie l'élément de priorité minimale sans le retirer."""
        if self.est_vide():
            raise IndexError("peek sur un tas vide")
        return self._donnees[0]

    def extraire_min(self) -> tuple[float, Any]:
        """Retire et renvoie l'élément de priorité minimale."""
        if self.est_vide():
            raise IndexError("extraire_min sur un tas vide")

        mini = self._donnees[0]
        dernier = self._donnees.pop()
        if self._donnees:
            self._donnees[0] = dernier
            self._descendre(0)
        return mini

    def _remonter(self, i: int) -> None:
        """Remonte l'élément à l'indice i tant que nécessaire."""
        while i > 0:
            parent = (i - 1) // 2
            if self._donnees[i][0] < self._donnees[parent][0]:
                self._donnees[i], self._donnees[parent] = (
                    self._donnees[parent], self._donnees[i]
                )
                i = parent
            else:
                break

    def _descendre(self, i: int) -> None:
        """Fait descendre l'élément à l'indice i si un fils plus petit existe."""
        n = len(self._donnees)
        while True:
            gauche = 2 * i + 1
            droite = 2 * i + 2
            plus_petit = i

            if (gauche < n
                    and self._donnees[gauche][0] < self._donnees[plus_petit][0]):
                plus_petit = gauche
            if (droite < n
                    and self._donnees[droite][0] < self._donnees[plus_petit][0]):
                plus_petit = droite

            if plus_petit == i:
                break

            self._donnees[i], self._donnees[plus_petit] = (
                self._donnees[plus_petit], self._donnees[i]
            )
            i = plus_petit


class FilePriorite:
    """File de priorité minimale fondée sur TasBinaire."""

    def __init__(self) -> None:
        self._tas = TasBinaire()

    def est_vide(self) -> bool:
        return self._tas.est_vide()

    def inserer(self, priorite: float, valeur: Any) -> None:
        self._tas.inserer(priorite, valeur)

    def peek(self) -> tuple[float, Any]:
        return self._tas.peek()

    def extraire_min(self) -> tuple[float, Any]:
        return self._tas.extraire_min()


class GrapheOriente:
    """Graphe orienté représenté par une liste d'adjacence."""

    def __init__(self) -> None:
        self._adj: dict[Any, list[Any]] = {}

    def ajouter_sommet(self, s: Any) -> None:
        if s not in self._adj:
            self._adj[s] = []

    def ajouter_arete(self, u: Any, v: Any) -> None:
        self.ajouter_sommet(u)
        self.ajouter_sommet(v)
        self._adj[u].append(v)

    def voisins(self, s: Any) -> list[Any]:
        # Renvoie une copie pour protéger la structure interne du graphe.
        return list(self._adj.get(s, []))
