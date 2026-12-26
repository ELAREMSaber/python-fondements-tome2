"""Script 2.43 : Anagrammes, fréquences différentes et traitement exact des caractères."""

from script_42_anagrammes_hachage import sont_anagrammes


if __name__ == "__main__":
    for premiere, seconde in [("python", "nothpy"),
                              ("école", "colle"),
                              ("", ""),
                              ("École", "école"),
                              ("a b", "ab ")]:
        resultat = sont_anagrammes(premiere, seconde)
        assert resultat == (sorted(premiere) == sorted(seconde))
        print(repr(premiere), repr(seconde), ":", resultat)
