import unicodedata

def cle_auteur(nom):
    """Clé sans casse, indépendante du codage des accents."""
    decompose = unicodedata.normalize("NFD", nom.strip())
    return unicodedata.normalize("NFD", decompose.casefold())

compose = "Émile Zola"                             # É : un caractère
decompose = unicodedata.normalize("NFD", compose)  # E, puis un accent
print(len(compose), len(decompose))
print(compose.casefold() == decompose.casefold())
print(cle_auteur(" ÉMILE ZOLA ") == cle_auteur(decompose))
