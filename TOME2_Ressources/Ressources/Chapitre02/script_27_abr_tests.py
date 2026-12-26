"""Script 2.27 : Arbre vide, ABR valide, violation profonde et doublon."""

from script_24_abr_noeud import Noeud
from script_25_abr_validation_recursive import est_abr_recursif
from script_26_abr_validation_iterative import est_abr_iteratif


if __name__ == "__main__":
    valide = Noeud(4, Noeud(2, Noeud(1), Noeud(3)), Noeud(7))
    violation = Noeud(4, Noeud(2, Noeud(1), Noeud(6)), Noeud(7))
    doublon = Noeud(3, Noeud(2), Noeud(3))
    for nom, arbre, attendu in [("Vide", None, True),
                                ("Valide", valide, True),
                                ("Violation", violation, False),
                                ("Doublon", doublon, False)]:
        recursif = est_abr_recursif(arbre)
        iteratif = est_abr_iteratif(arbre)
        assert recursif == iteratif == attendu
        print(f"{nom} : {recursif} {iteratif}")
