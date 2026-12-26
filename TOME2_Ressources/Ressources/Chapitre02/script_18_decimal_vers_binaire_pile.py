"""Script 2.18 : Conversion binaire par divisions et dépilement."""

def decimal_vers_binaire(nombre):
    """Renvoie l'écriture binaire d'un entier Python positif ou nul."""
    if type(nombre) is not int:
        raise TypeError("Un entier Python est attendu.")
    if nombre < 0:
        raise ValueError("Le nombre doit être positif ou nul.")
    if nombre == 0:
        return "0"
    pile = []
    quotient = nombre
    while quotient:
        quotient, reste = divmod(quotient, 2)
        pile.append(str(reste))
    bits = []
    while pile:
        bits.append(pile.pop())
    return "".join(bits)


if __name__ == "__main__":
    for valeur in [0, 1, 2, 5, 13, 42]:
        resultat = decimal_vers_binaire(valeur)
        assert resultat == bin(valeur)[2:]
        print(valeur, "->", resultat)
