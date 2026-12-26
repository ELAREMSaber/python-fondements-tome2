"""Script 2.23 : Simulation et comparaison des sélections externes."""

import heapq



class Ascenseur:
    """Modèle discret sans durée de trajet ni contrainte de sécurité."""

    def __init__(self, etage_initial=0):
        self._verifier_etage(etage_initial)
        self.etage = etage_initial
        self._pile_internes = []
        self._externes = []

    @staticmethod
    def _verifier_etage(etage):
        if type(etage) is not int:
            raise TypeError("Un étage doit être un entier.")

    def demander_interne(self, etage):
        """Enregistre une occurrence de demande interne."""
        self._verifier_etage(etage)
        self._pile_internes.append(etage)

    def demander_externe(self, etage):
        """Enregistre une occurrence de demande externe."""
        self._verifier_etage(etage)
        self._externes.append(etage)

    def _prochaine_externe_par_proximite(self):
        position = min(range(len(self._externes)),
                       key=lambda i: (abs(self._externes[i] - self.etage), i))
        return self._externes.pop(position)

    def _prochaine_externe_par_tas(self):
        # Variante à comparer : reconstruire un tas à chaque décision.
        tas = [(abs(etage - self.etage), ordre, etage)
               for ordre, etage in enumerate(self._externes)]
        heapq.heapify(tas)
        _, position, etage = heapq.heappop(tas)
        del self._externes[position]  # Retirer cette occurrence précise.
        return etage

    def servir_un_pas(self):
        """Sert une demande ; renvoie l'étage, ou None si aucune ne reste."""
        if self._pile_internes:
            cible = self._pile_internes.pop()
        elif self._externes:
            cible = self._prochaine_externe_par_proximite()
        else:
            return None
        self.etage = cible
        return cible

    def simuler(self):
        """Renvoie les arrêts des demandes enregistrées, en nombre fini."""
        arrets = []
        while self._pile_internes or self._externes:
            arrets.append(self.servir_un_pas())
        return arrets


if __name__ == "__main__":
    ascenseur = Ascenseur(5)
    for etage in [1, 8, 3, 10, 6]:
        ascenseur.demander_externe(etage)
    for etage in [7, 2]:
        ascenseur.demander_interne(etage)
    print("Arrêts :", ascenseur.simuler())
