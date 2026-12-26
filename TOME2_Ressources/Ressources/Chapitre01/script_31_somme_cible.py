"""Script 1.31 : Recherche d'une somme cible par retour sur trace."""

def somme_cible(nombres, cible):
    """Recherche une combinaison dont la somme vaut cible."""
    if type(cible) is not int or cible < 0:
        raise ValueError("La cible doit être un entier naturel.")
    if any(type(x) is not int or x <= 0 for x in nombres):
        raise ValueError("Les nombres doivent être des entiers "
                         "strictement positifs.")

    solution = []

    def explorer(position, somme_actuelle):
        # La somme cible est atteinte.
        if somme_actuelle == cible:
            return True
        # La branche ne peut plus produire une solution admissible.
        if somme_actuelle > cible or position == len(nombres):
            return False
        # Premier choix : retenir le nombre courant.
        solution.append(nombres[position])

        if explorer(position + 1, somme_actuelle + nombres[position]):
            return True
        # Retour sur trace : on annule le choix précédent.
        solution.pop()
        # Second choix : ignorer le nombre courant.
        return explorer(position + 1, somme_actuelle)

    if explorer(0, 0):
        return solution

    return None


if __name__ == "__main__":
    nombres = [3, 4, 7, 10, 12]
    print(somme_cible(nombres, 17))  # [3, 4, 10]
