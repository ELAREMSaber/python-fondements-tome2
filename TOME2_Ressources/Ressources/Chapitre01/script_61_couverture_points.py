"""Script 1.61 : Couverture gloutonne de points par intervalles de longueur lambda."""

from math import isfinite

def couvrir_points(positions, longueur, afficher_etapes=False):
    """Couvre les points par un minimum d'intervalles [x, x+longueur]."""
    if type(longueur) not in (int, float):
        raise TypeError("La longueur doit être de type int ou float.")
    if longueur <= 0 or (type(longueur) is float and not isfinite(longueur)):
        raise ValueError("La longueur doit être finie et strictement "
                         "positive.")
    for x in positions:
        if type(x) not in (int, float):
            raise TypeError("Chaque position doit être de type int ou "
                            "float.")
        if type(x) is float and not isfinite(x):
            raise ValueError("Les positions flottantes doivent être finies.")
    points = sorted(positions)
    debuts = []
    i = 0
    while i < len(points):
        debut = points[i]
        droite = debut + longueur
        if type(droite) is float and not isfinite(droite):
            raise OverflowError("Une borne dépasse la plage des flottants.")
        debuts.append(debut)
        if afficher_etapes:
            print(f"Intervalle [{debut:.2f}, {droite:.2f}]")
        i += 1
        while i < len(points) and points[i] <= droite:
            i += 1
    return len(debuts), debuts


if __name__ == "__main__":
    positions = [2.10, 2.18, 2.35, 3.01, 5.20, 5.28, 5.38, 9.00]
    nombre, debuts = couvrir_points(positions, 0.25, afficher_etapes=True)
    print("Nombre minimal d'intervalles :", nombre)
    print("Débuts :", [f"{x:.2f}" for x in debuts])
