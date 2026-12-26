"""Script 2.14 : Extension de la table à sondage linéaire avec réhachage."""

from script_13_adressage_ouvert_lineaire import TableHachageAdressageOuvert


class TableHachageOuverteExtensible(TableHachageAdressageOuvert):
    """Table à clés textuelles, agrandie avant de dépasser la charge 0.7."""

    def __init__(self, taille):
        super().__init__(taille)
        self.nombre_cles = 0

    def _redimensionner(self, nouvelle_taille):
        """Repositionne les clés ; leur nombre reste inchangé."""
        anciennes_cles = self.cles
        anciennes_valeurs = self.valeurs
        self.taille = nouvelle_taille
        self.cles = [None] * nouvelle_taille
        self.valeurs = [None] * nouvelle_taille
        for cle, valeur in zip(anciennes_cles, anciennes_valeurs):
            if cle is not None:
                # Appeler la méthode de base évite un réhachage récursif.
                super().inserer(cle, valeur)

    def inserer(self, cle, valeur):
        """Ne compte une entrée supplémentaire que pour une clé nouvelle."""
        indice = self._chercher_indice(cle)
        if indice is not None and self.cles[indice] is not None:
            self.valeurs[indice] = valeur
            return
        nouvelle_taille = self.taille
        while 10 * (self.nombre_cles + 1) > 7 * nouvelle_taille:
            nouvelle_taille *= 2
        if nouvelle_taille != self.taille:
            self._redimensionner(nouvelle_taille)
        super().inserer(cle, valeur)
        self.nombre_cles += 1


if __name__ == "__main__":
    table = TableHachageOuverteExtensible(1)
    for cle in ["ab", "ba", "abc", "cab"]:
        table.inserer(cle, len(cle))
    print("Entrées :", table.nombre_cles)
    print("Capacité :", table.taille)
    print("Valeur de ba :", table.obtenir("ba"))
