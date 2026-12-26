"""Script 1.39 : Vérification récursive de palindrome avec normalisation."""

import unicodedata

def est_palindrome(chaine):
    """Teste le palindrome après normalisation, avec copies de segments."""
    # Étape 1 : Normalisation
    chaine_normalisee = ''.join(c for c in unicodedata.normalize(
        "NFC", chaine.casefold()) if c.isalnum())
    # Fonction récursive auxiliaire
    return _est_palindrome_rec(chaine_normalisee)

def _est_palindrome_rec(chaine_reduite):
    """Teste récursivement une chaîne déjà normalisée."""
    # Étape 2 : Cas de base
    if len(chaine_reduite) <= 1:
        return True
    # Étape 3 : Cas récursif
    if chaine_reduite[0] == chaine_reduite[-1]:
        return _est_palindrome_rec(chaine_reduite[1:-1])
    else:
        return False


if __name__ == "__main__":
    # Exemples d'utilisation
    print(est_palindrome("radar"))                         # True
    print(est_palindrome("Été")) # True
    print(est_palindrome("Engage le jeu que je le gagne"))   # True
    print(est_palindrome("Python"))  # False
    print(est_palindrome(""))        # True
