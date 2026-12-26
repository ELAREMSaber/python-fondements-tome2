"""Script 1.63 : Combinaisons atteignant une somme cible."""

def combinaisons_somme_cible(nombres, cible):
    """Retourne toutes les combinaisons dont la somme vaut cible."""
    if type(cible) is not int or cible < 0:
        raise ValueError("La cible doit être un entier naturel.")
    if any(type(x) is not int or x <= 0 for x in nombres):
        raise ValueError("Les nombres doivent être des entiers "
                         "strictement positifs.")
    if len(set(nombres)) != len(nombres):
        raise ValueError("Les nombres doivent être distincts.")

    solutions = []
    combinaison = []

    def explorer(position, somme_actuelle):
        # Une solution valide est trouvée.
        if somme_actuelle == cible:
            solutions.append(combinaison.copy())
            return
        # La branche ne peut plus conduire à une solution.
        if somme_actuelle > cible or position == len(nombres):
            return
        # Choix 1 : retenir le nombre courant.
        combinaison.append(nombres[position])
        explorer(position + 1, somme_actuelle + nombres[position])
        # Retour sur trace : annuler le choix précédent.
        combinaison.pop()
        # Choix 2 : ignorer le nombre courant.
        explorer(position + 1, somme_actuelle)

    explorer(0, 0)
    return solutions


if __name__ == "__main__":
    nombres = [3, 4, 7, 10, 12]
    cible = 17

    solutions = combinaisons_somme_cible(nombres, cible)
    print(solutions)
