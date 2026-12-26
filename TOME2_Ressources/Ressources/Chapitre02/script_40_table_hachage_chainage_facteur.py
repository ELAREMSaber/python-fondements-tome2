"""Script 2.40 : Table à chaînage avec recherche, suppression et compteur."""

class TableHachageChainage:
    """Associations à clés hachables ; None est une valeur autorisée."""

    def __init__(self, taille=8):
        if type(taille) is not int or taille <= 0:
            raise ValueError("La taille doit être un entier strictement "
                             "positif.")
        self.taille = taille
        self.table = [[] for _ in range(taille)]
        self.nombre_cles = 0

    def _indice(self, cle):
        return hash(cle) % self.taille

    def inserer(self, cle, valeur):
        """Insère une clé nouvelle ou remplace uniquement sa valeur."""
        compartiment = self.table[self._indice(cle)]
        for position, (ancienne_cle, _) in enumerate(compartiment):
            if ancienne_cle is cle or ancienne_cle == cle:
                compartiment[position] = (ancienne_cle, valeur)
                return
        compartiment.append((cle, valeur))
        self.nombre_cles += 1

    def obtenir(self, cle, defaut=None):
        """Renvoie la valeur associée, ou defaut si la clé est absente."""
        for ancienne_cle, valeur in self.table[self._indice(cle)]:
            if ancienne_cle is cle or ancienne_cle == cle:
                return valeur
        return defaut

    def contient(self, cle):
        """Teste la présence indépendamment de la valeur associée."""
        return any(ancienne_cle is cle or ancienne_cle == cle
                   for ancienne_cle, _ in self.table[self._indice(cle)])

    def supprimer(self, cle):
        """Renvoie True si une association a été supprimée, False sinon."""
        compartiment = self.table[self._indice(cle)]
        for position, (ancienne_cle, _) in enumerate(compartiment):
            if ancienne_cle is cle or ancienne_cle == cle:
                del compartiment[position]
                self.nombre_cles -= 1
                return True
        return False

    def facteur_de_charge(self):
        """Renvoie le nombre de clés distinctes divisé par la capacité."""
        return self.nombre_cles / self.taille
