"""Script 2.47 : Caractère unique, absence et chaîne vide."""

from script_46_premier_non_repete import premier_caractere_unique


if __name__ == "__main__":
    for chaine in ["abracadabra", "aabb", "", "ééà"]:
        print(repr(chaine), ":", premier_caractere_unique(chaine))
