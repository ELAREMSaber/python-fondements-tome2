"""Script 2.41 : Collisions forcées, mise à jour et valeur None."""

from script_40_table_hachage_chainage_facteur import TableHachageChainage


if __name__ == "__main__":
    # Les entiers 0, 4 et 8 ont ici le même indice modulo 4.
    table = TableHachageChainage(4)
    for cle in [0, 4, 8]:
        table.inserer(cle, cle * cle)
    table.inserer(4, None)
    assert table.nombre_cles == 3
    assert table.contient(4) and table.obtenir(4) is None
    assert not table.contient(12)
    print("Clés distinctes :", table.nombre_cles)
    print("Charge :", table.facteur_de_charge())
    print("Clé 4 présente :", table.contient(4))
    print("Suppression de 0 :", table.supprimer(0))
    print("Valeur de 8 :", table.obtenir(8))
