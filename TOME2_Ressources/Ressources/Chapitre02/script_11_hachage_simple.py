"""Script 2.11 : Calcul d'un indice et exemple de collision."""

def indice_naif(cle, taille=10):
    """Hachage peu dispersant : longueur modulo taille."""
    if type(taille) is not int or taille <= 0:
        raise ValueError("La taille doit être un entier strictement "
                         "positif.")
    return len(cle) % taille


if __name__ == "__main__":
    print("pomme :", indice_naif("pomme"))
    print("poire :", indice_naif("poire"))
