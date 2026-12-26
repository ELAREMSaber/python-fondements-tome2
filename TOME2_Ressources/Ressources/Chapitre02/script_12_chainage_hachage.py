"""Script 2.12 : Table à chaînage avec clés textuelles."""

class TableHachageChainageSimple:
    """Table pédagogique à compartiments représentés par des listes."""

    def __init__(self, taille):
        if type(taille) is not int or taille <= 0:
            raise ValueError("La taille doit être un entier strictement "
                             "positif.")
        self.taille = taille
        self.table = [[] for _ in range(taille)]

    def _indice(self, cle):
        if not isinstance(cle, str):
            raise TypeError("Une clé textuelle est attendue.")
        return sum(ord(caractere) for caractere in cle) % self.taille

    def inserer(self, cle, valeur):
        """Ajoute une association ou remplace la valeur existante."""
        compartiment = self.table[self._indice(cle)]
        for position, (ancienne_cle, _) in enumerate(compartiment):
            if ancienne_cle == cle:
                compartiment[position] = (cle, valeur)
                return
        compartiment.append((cle, valeur))

    def obtenir(self, cle, defaut=None):
        """Renvoie la valeur, ou defaut si la clé est absente."""
        for ancienne_cle, valeur in self.table[self._indice(cle)]:
            if ancienne_cle == cle:
                return valeur
        return defaut


if __name__ == "__main__":
    table = TableHachageChainageSimple(4)
    table.inserer("ab", 10)
    table.inserer("ba", 20)  # Même indice, mais clé différente.
    table.inserer("ab", 30)  # Mise à jour, sans créer un doublon.
    print(table.obtenir("ab"), table.obtenir("ba"))
