"""Script 1.44 : Tri fusion avec traces de division et de fusion."""

def fusion(gauche, droite, profondeur=0):
    """
    Fusionne les listes triées 'gauche' et 'droite' en une seule.
    'profondeur' sert à indenter l'affichage pour visualiser la profondeur.
    La fusion est stable si les éléments de 'gauche' sont prioritaires
    en cas d'égalité.
    """
    i, j = 0, 0
    resultat = []
    print("  " * profondeur + f"--> Fusion de {gauche} et {droite}")
    while i < len(gauche) and j < len(droite):
        if gauche[i] <= droite[j]:
            resultat.append(gauche[i])
            i += 1
        else:
            resultat.append(droite[j])
            j += 1
    # Ajoute les restes
    if i < len(gauche):
        resultat.extend(gauche[i:])
    if j < len(droite):
        resultat.extend(droite[j:])
    print("  " * profondeur + f"<-- Résultat fusion : {resultat}")
    return resultat

def tri_fusion_trace(tab, profondeur=0):
    """
    Tri fusion récursif avec affichage des étapes.
    - Cas de base : liste de taille 0 ou 1, déjà triée.
    - Cas récursif : division en deux moitiés, tri de chaque moitié,
      puis fusion stable.
    """
    print("  " * profondeur + f"Divise : {tab}")
    if len(tab) <= 1:
        return tab[:]
    milieu = len(tab) // 2
    gauche = tri_fusion_trace(tab[:milieu], profondeur + 1)
    droite = tri_fusion_trace(tab[milieu:], profondeur + 1)
    return fusion(gauche, droite, profondeur)


# Exemple d'utilisation
if __name__ == "__main__":
    donnees = [38, 27, 43, 3, 9, 82, 10]
    resultat = tri_fusion_trace(donnees)
    print("Tri final :", resultat)
