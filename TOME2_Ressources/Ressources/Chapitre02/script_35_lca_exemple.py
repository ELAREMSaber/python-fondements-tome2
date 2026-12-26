"""Script 2.35 : Ancêtre commun de deux nœuds, d'un ancêtre et d'un nœud identique."""

from script_24_abr_noeud import Noeud
from script_33_lca_recursif import ancetre_commun
from script_34_lca_iteratif import ancetre_commun_iteratif


if __name__ == "__main__":
    racine = Noeud(20, Noeud(10, Noeud(5), Noeud(15)),
                   Noeud(30, None, Noeud(35)))
    for premiere, seconde in [(5, 15),
                              (10, 15),
                              (15, 15),
                              (5, 35)]:
        recursif = ancetre_commun(racine, premiere, seconde)
        iteratif = ancetre_commun_iteratif(racine, premiere, seconde)
        assert recursif is iteratif
        print(f"Ancêtre commun de {premiere} et {seconde} : {recursif.valeur}")
