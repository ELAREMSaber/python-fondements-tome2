"""Script 2.7 : Parcours préfixé, infixé et postfixé."""

from script_05_arbre_exemple import arbre_exemple


def parcours_binaire(arbre, racine, ordre):
    """Renvoie les nœuds d'un arbre fini, sans cycle ni enfant partagé."""
    if ordre not in ("prefixe", "infixe", "postfixe"):
        raise ValueError("Ordre de parcours inconnu.")
    resultat = []

    def visiter(noeud):
        if noeud is None:
            return
        gauche, droite = arbre[noeud]
        if ordre == "prefixe":
            resultat.append(noeud)
        visiter(gauche)
        if ordre == "infixe":
            resultat.append(noeud)
        visiter(droite)
        if ordre == "postfixe":
            resultat.append(noeud)

    visiter(racine)
    return resultat


if __name__ == "__main__":
    for ordre, nom in [("prefixe", "Préfixé"),
                       ("infixe", "Infixé"),
                       ("postfixe", "Postfixé")]:
        print(f"{nom} :", " ".join(parcours_binaire(arbre_exemple, "A", ordre)))
