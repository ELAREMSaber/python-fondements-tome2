"""Script 2.42 : Comparaison de chaînes par fréquences exactes."""

def sont_anagrammes(premiere_chaine, seconde_chaine):
    """Compare les caractères, en conservant casse, accents et espaces."""
    if len(premiere_chaine) != len(seconde_chaine):
        return False
    frequences = {}
    for caractere in premiere_chaine:
        frequences[caractere] = frequences.get(caractere, 0) + 1
    for caractere in seconde_chaine:
        if frequences.get(caractere, 0) == 0:
            return False
        frequences[caractere] -= 1
    return True
