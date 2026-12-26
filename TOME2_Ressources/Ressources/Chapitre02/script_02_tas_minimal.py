"""Script 2.2 : Tas binaire minimal implémenté sur une liste."""

class TasMin:
    """Tas binaire minimal stocké dans une liste indexée à partir de zéro."""

    def __init__(self, valeurs=()):
        self._t = list(valeurs)
        # Construction ascendante : du dernier nœud interne à la racine.
        for i in range(len(self._t) // 2 - 1, -1, -1):
            self._descendre(i)

    def __len__(self):
        return len(self._t)

    def minimum(self):
        """Renvoie la racine d'un tas non vide, sans la retirer."""
        if not self._t:
            raise IndexError("Le tas est vide.")
        return self._t[0]

    def inserer(self, valeur):
        """Ajoute valeur en fin de liste, puis la fait remonter."""
        self._t.append(valeur)
        self._monter(len(self._t) - 1)

    def extraire_min(self):
        """Retire et renvoie la racine d'un tas non vide."""
        if not self._t:
            raise IndexError("Le tas est vide.")
        racine = self._t[0]
        derniere = self._t.pop()
        if self._t:
            self._t[0] = derniere
            self._descendre(0)
        return racine

    def _monter(self, i):
        t = self._t
        while i > 0:
            parent = (i - 1) // 2
            if not t[i] < t[parent]:
                break
            t[i], t[parent] = t[parent], t[i]
            i = parent

    def _descendre(self, i):
        t, n = self._t, len(self._t)
        while True:
            plus_petit = i
            for enfant in (2 * i + 1, 2 * i + 2):
                if enfant < n and t[enfant] < t[plus_petit]:
                    plus_petit = enfant
            if plus_petit == i:
                return
            t[i], t[plus_petit] = t[plus_petit], t[i]
            i = plus_petit


if __name__ == "__main__":
    tas = TasMin([7, 3, 9, 1, 5])
    tas.inserer(2)
    print(tas.minimum())
    print([tas.extraire_min() for _ in range(len(tas))])
