def formater_liste(livres):
    if not livres:
        return "Aucun livre."
    return "\n".join(f"{livre['titre']} ({livre['annee']})"
                     for livre in livres)

def formater_bilan(livres):
    return f"Nombre d'ouvrages : {len(livres)}"
