"""Script 1.13 : Tri fusion stable modifiant la liste reçue."""

def tri_fusion(table):
    """Trie la liste reçue, de manière stable, et renvoie None."""
    if len(table) <= 1:
        return

    milieu = len(table) // 2
    gauche = table[:milieu]
    droite = table[milieu:]
    tri_fusion(gauche)
    tri_fusion(droite)

    i = j = k = 0
    while i < len(gauche) and j < len(droite):
        # À égalité, conserver l'ordre initial en choisissant à gauche.
        if gauche[i] <= droite[j]:
            table[k] = gauche[i]
            i += 1
        else:
            table[k] = droite[j]
            j += 1
        k += 1

    while i < len(gauche):
        table[k] = gauche[i]
        i += 1
        k += 1
    while j < len(droite):
        table[k] = droite[j]
        j += 1
        k += 1
