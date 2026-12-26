"""Script 2.32 : Cycles, convergence de branches et sommet terminal implicite."""

from script_30_cycle_recursif import a_cycle_recursif
from script_31_cycle_iteratif import a_cycle_iteratif


if __name__ == "__main__":
    cas = [("Vide", {}, False),
           ("Boucle", {"A": ["A"]}, True),
           ("Cycle", {"A": ["B"], "B": ["C"], "C": ["A"]}, True),
           ("Branches réunies", {"A": ["B", "C"], "B": ["D"],
                                "C": ["D"], "D": []}, False),
           ("Destination implicite", {"A": ["B"]}, False),
           ("Composantes", {"A": [], "B": ["C"], "C": ["B"]}, True)]
    for nom, graphe, attendu in cas:
        recursif = a_cycle_recursif(graphe)
        iteratif = a_cycle_iteratif(graphe)
        assert recursif == iteratif == attendu
        print(f"{nom} : {recursif} {iteratif}")

    # La pile explicite n'est pas limitée par la profondeur des appels Python.
    chaine = {i: [i + 1] for i in range(5000)}
    chaine[5000] = []
    assert not a_cycle_iteratif(chaine)
