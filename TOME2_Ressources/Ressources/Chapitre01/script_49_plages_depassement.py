"""Script 1.49 : Plages de dépassement : décomposition récursive et parcours linéaire."""


Intervalle = tuple[int, int]  # [debut, fin] inclusifs

def _fusion_si_necessaire(gauche: list[Intervalle],
                          droite: list[Intervalle]) -> list[Intervalle]:
    """Réunit la dernière plage de gauche et la première de droite
    lorsqu'elles sont contiguës au point de coupure."""
    if not gauche:
        return droite
    if not droite:
        return gauche

    resultat = gauche[:-1]  # tout sauf le dernier
    debut_gauche, fin_gauche = gauche[-1]
    debut_droite, fin_droite = droite[0]

    if fin_gauche + 1 == debut_droite:  # plages contiguës
        # On fusionne en un seul intervalle continu
        fusion = (debut_gauche, fin_droite)
        resultat.append(fusion)
        resultat.extend(droite[1:])
    else:
        # aucune fusion à la frontière
        resultat.append((debut_gauche, fin_gauche))
        resultat.extend(droite)
    return resultat

def _anomalies_rec(signal: list[float], seuil: float,
                    debut: int, fin: int) -> list[Intervalle]:
    """
    Traite signal[debut:fin], sans créer cette sous-liste.
    Renvoie les plages maximales où abs(signal[i]) > seuil.
    Les extrémités des plages renvoyées sont des indices inclusifs.
    """
    n = fin - debut
    if n <= 0:
        return []
    if n == 1:
        return [(debut, debut)] if abs(signal[debut]) > seuil else []

    milieu = debut + n // 2
    gauche = _anomalies_rec(signal, seuil, debut, milieu)
    droite = _anomalies_rec(signal, seuil, milieu, fin)
    return _fusion_si_necessaire(gauche, droite)

def anomalies_diviser_pour_regner(signal: list[float],
                                 seuil: float) -> list[Intervalle]:
    """Renvoie les plages où abs(signal[i]) > seuil.
    Coût au pire O(n log n), copies de listes comprises.
    """
    return _anomalies_rec(signal, seuil, 0, len(signal))

# Référence linéaire : un seul parcours, pour comparaison.
def anomalies_lineaire(signal: list[float],
                       seuil: float) -> list[Intervalle]:
    """
    Balayage linéaire O(n) : ouvre un intervalle lorsqu'on franchit le seuil,
    le referme lorsque la valeur absolue devient <= seuil, ou à la fin.
    """
    resultat: list[Intervalle] = []
    debut_plage = None
    for i, v in enumerate(signal):
        if abs(v) > seuil:
            if debut_plage is None:
                debut_plage = i
        else:
            if debut_plage is not None:
                resultat.append((debut_plage, i - 1))
                debut_plage = None
    if debut_plage is not None:
        resultat.append((debut_plage, len(signal) - 1))
    return resultat


# Exemple d'utilisation
if __name__ == "__main__":
    signal = [0.1, 1.2, 1.4, 0.3, -2.1, -2.2, -0.1, 0.0, 3.5, 3.6, 0.2]
    seuil = 1.0
    # Les deux méthodes donnent [(1, 2), (4, 5), (8, 9)].
    print(anomalies_diviser_pour_regner(signal, seuil))
    print(anomalies_lineaire(signal, seuil))
