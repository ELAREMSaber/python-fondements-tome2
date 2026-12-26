"""Script 2.28 : Plus court chemin par parcours en largeur."""

from collections import deque



def plus_court_chemin_largeur(graphe, source, cible):
    """Renvoie un chemin minimal ; None si une extrémité est absente
    ou si la destination est inaccessible.

    Les identifiants sont hachables ; chaque voisin est une clé du graphe.
    """
    if source not in graphe or cible not in graphe:
        return None
    if source is cible or source == cible:
        return [source]
    file = deque([source])
    predecesseurs = {source: source}
    while file:
        sommet = file.popleft()
        for voisin in graphe[sommet]:
            if voisin in predecesseurs:
                continue
            predecesseurs[voisin] = sommet
            if voisin is cible or voisin == cible:
                chemin = [cible]
                # Identité puis égalité, comme dict : voir les conventions.
                while chemin[-1] is not source and chemin[-1] != source:
                    chemin.append(predecesseurs[chemin[-1]])
                chemin.reverse()
                return chemin
            file.append(voisin)
    return None
