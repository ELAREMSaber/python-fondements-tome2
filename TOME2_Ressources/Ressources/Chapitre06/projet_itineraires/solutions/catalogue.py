import unicodedata

def cle_auteur(nom):
    """Clé sans casse, indépendante du codage des accents."""
    decompose = unicodedata.normalize("NFD", nom.strip())
    return unicodedata.normalize("NFD", decompose.casefold())

def rechercher_auteur(catalogue, auteur):
    """Renvoie des copies des notices, dans l'ordre du catalogue."""
    cle = cle_auteur(auteur)
    if not cle:
        raise ValueError("Le nom d'auteur ne doit pas être vide.")
    return [dict(livre) for livre in catalogue
        if cle_auteur(livre["auteur"]) == cle]

