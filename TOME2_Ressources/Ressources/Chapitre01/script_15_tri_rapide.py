"""Script 1.15 : Tri rapide (version fonctionnelle pour la lisibilité)."""

def tri_rapide(table):
    """Renvoie une nouvelle liste triée, sans modifier table."""
    # Cas de base : tableau vide ou un seul élément
    if len(table) <= 1:
        return table.copy()
    pivot = table[0]  # choix du pivot (ici, premier élément)
    # Les éléments égaux au pivot, sauf le pivot lui-même, vont à gauche.
    gauche = [x for x in table[1:] if x <= pivot]
    droite = [x for x in table[1:] if x > pivot]
    # Tri récursif et concaténation des résultats
    return tri_rapide(gauche) + [pivot] + tri_rapide(droite)


if __name__ == "__main__":
    # Exemple d'utilisation
    table = [90, 64, 20, 250, 34, 25, 12, 22, 11, 90]
    print("Le tableau trié est :", tri_rapide(table))
