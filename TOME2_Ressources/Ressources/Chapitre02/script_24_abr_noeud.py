"""Script 2.24 : Nœud binaire commun aux exercices sur les ABR."""

class Noeud:
    """Nœud à valeur ordonnable ; None représente un sous-arbre vide."""

    def __init__(self, valeur, gauche=None, droite=None):
        self.valeur = valeur
        self.gauche = gauche
        self.droite = droite
