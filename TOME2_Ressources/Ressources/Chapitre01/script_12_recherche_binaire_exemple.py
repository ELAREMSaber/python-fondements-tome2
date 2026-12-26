"""Script 1.12 : Appel de la recherche binaire récursive."""

from script_11_recherche_binaire import recherche_binaire_recursive




if __name__ == "__main__":
    table = [1, 3, 5, 7, 9, 11, 13, 15, 17, 19]
    resultat = recherche_binaire_recursive(table, 9, 0, len(table) - 1)
    print(resultat)  # 4
