"""Script 2.13 : Sondage linéaire borné : insertion et recherche."""

class TableHachageAdressageOuvert:
    """Table de taille fixe, à clés textuelles, sans suppression."""

    def __init__(self, taille):
        if type(taille) is not int or taille <= 0:
            raise ValueError("La taille doit être un entier strictement "
                             "positif.")
        self.taille = taille
        self.cles = [None] * taille
        self.valeurs = [None] * taille

    def _chercher_indice(self, cle):
        """Trouve la case de la clé, une case libre ou None si saturation."""
        if not isinstance(cle, str):
            raise TypeError("Une clé textuelle est attendue.")
        depart = sum(ord(caractere) for caractere in cle) % self.taille
        for decalage in range(self.taille):
            indice = (depart + decalage) % self.taille
            if self.cles[indice] is None or self.cles[indice] == cle:
                return indice
        return None

    def inserer(self, cle, valeur):
        """Insère ou met à jour ; signale la saturation sans perte."""
        indice = self._chercher_indice(cle)
        if indice is None:
            raise RuntimeError("La table de hachage est pleine.")
        self.cles[indice] = cle
        self.valeurs[indice] = valeur

    def obtenir(self, cle, defaut=None):
        """Renvoie une valeur, ou defaut si la clé est absente."""
        indice = self._chercher_indice(cle)
        if indice is None or self.cles[indice] is None:
            return defaut
        return self.valeurs[indice]


if __name__ == "__main__":
    table = TableHachageAdressageOuvert(3)
    for cle, valeur in [("ab", 10),
                        ("ba", 20),
                        ("c", 30)]:
        table.inserer(cle, valeur)
    table.inserer("ba", 99)  # Mise à jour possible même dans une table pleine.
    print(table.obtenir("ab"), table.obtenir("ba"), table.obtenir("absent"))
