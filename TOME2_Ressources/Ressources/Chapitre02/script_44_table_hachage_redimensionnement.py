"""Script 2.44 : Table à chaînage extensible avec seuil effectivement respecté."""

import math

from script_40_table_hachage_chainage_facteur import TableHachageChainage



class TableHachageExtensible(TableHachageChainage):
    """Agrandit la capacité avant de dépasser un seuil de charge positif."""

    def __init__(self, taille_initiale=8, seuil_charge=0.7):
        super().__init__(taille_initiale)
        if type(seuil_charge) not in (int, float):
            raise TypeError("Le seuil doit être un nombre.")
        if seuil_charge <= 0 or (type(seuil_charge) is float
                                  and not math.isfinite(seuil_charge)):
            raise ValueError("Le seuil doit être fini et strictement "
                             "positif.")
        self.seuil_charge = seuil_charge
        (self._numerateur_seuil,
         self._denominateur_seuil) = seuil_charge.as_integer_ratio()

    def _redimensionner(self, nouvelle_taille):
        """Redistribue les associations sans changer leur nombre."""
        nouvelle_table = [[] for _ in range(nouvelle_taille)]
        for compartiment in self.table:
            for cle, valeur in compartiment:
                indice = hash(cle) % nouvelle_taille
                nouvelle_table[indice].append((cle, valeur))
        self.table = nouvelle_table
        self.taille = nouvelle_taille

    def inserer(self, cle, valeur):
        """Met à jour sans agrandir ; dimensionne avant une insertion."""
        compartiment = self.table[self._indice(cle)]
        for position, (ancienne_cle, _) in enumerate(compartiment):
            if ancienne_cle is cle or ancienne_cle == cle:
                compartiment[position] = (ancienne_cle, valeur)
                return

        nouvelle_taille = self.taille
        while ((self.nombre_cles + 1) * self._denominateur_seuil
               > nouvelle_taille * self._numerateur_seuil):
            nouvelle_taille *= 2
        if nouvelle_taille != self.taille:
            self._redimensionner(nouvelle_taille)
        self.table[self._indice(cle)].append((cle, valeur))
        self.nombre_cles += 1
