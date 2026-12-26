"""Script 2.45 : Vérifications du redimensionnement et comparaison répétée des durées."""

from timeit import repeat

from script_40_table_hachage_chainage_facteur import TableHachageChainage
from script_44_table_hachage_redimensionnement import TableHachageExtensible



def construire_table(nombre, extensible):
    """Construit une table avec les mêmes clés, extensible ou non."""
    if extensible:
        table = TableHachageExtensible(8)
    else:
        table = TableHachageChainage(8)
    for cle in range(nombre):
        table.inserer(cle, cle * cle)
    return table


if __name__ == "__main__":
    # Cas qui exige plusieurs doublements avant la première insertion.
    table = TableHachageExtensible(1, seuil_charge=0.1)
    table.inserer("a", 1)
    numerateur, denominateur = table.seuil_charge.as_integer_ratio()
    assert table.nombre_cles * denominateur <= table.taille * numerateur
    capacite = table.taille
    table.inserer("a", 99)
    assert table.taille == capacite and table.nombre_cles == 1
    assert table.obtenir("a") == 99
    print("Capacité avec seuil 0.1 :", capacite)

    for nombre in [200, 1000]:
        fixe = construire_table(nombre, False)
        extensible = construire_table(nombre, True)
        assert all(fixe.obtenir(cle) == extensible.obtenir(cle) == cle * cle
                   for cle in range(nombre))
        for mode in [False, True]:
            duree = min(repeat(lambda: construire_table(nombre, mode),
                              repeat=3, number=1))
            print(f"n={nombre}, extensible={mode} : {duree:.6f} s")
