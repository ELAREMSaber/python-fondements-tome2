"""Script 1.40 : Test récursif de palindrome sans copie des sous-chaînes."""

import unicodedata

def est_palindrome_opt(chaine):
    """Teste le palindrome après normalisation, sans copie de segments."""
    # Normalisation
    chaine_normalisee = ''.join(c for c in unicodedata.normalize(
        "NFC", chaine.casefold()) if c.isalnum())
    n = len(chaine_normalisee)
    # Appel récursif avec indices
    return _est_palindrome_rec_opt(chaine_normalisee, 0, n - 1)

def _est_palindrome_rec_opt(chaine, debut, fin):
    """Compare les extrémités du segment inclusif debut:fin."""
    # Cas de base
    if debut >= fin:
        return True
    # Cas récursif
    if chaine[debut] == chaine[fin]:
        return _est_palindrome_rec_opt(chaine, debut + 1, fin - 1)
    else:
        return False
