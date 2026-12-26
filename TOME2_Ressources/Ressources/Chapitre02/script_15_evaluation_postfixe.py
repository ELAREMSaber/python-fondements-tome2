"""Script 2.15 : Évaluation exacte d'une expression postfixée avec une pile."""

from fractions import Fraction

def evaluer_postfixe(expression):
    """Évalue une expression postfixée d'entiers avec + - * / (exactement)."""
    operations = {"+": lambda a, b: a + b,
                  "-": lambda a, b: a - b,
                  "*": lambda a, b: a * b,
                  "/": lambda a, b: a / b}
    pile = []
    for jeton in expression.split():
        if jeton in operations:
            if len(pile) < 2:
                raise ValueError(f"Opérandes manquants pour {jeton!r}.")
            droite = pile.pop()          # Le dernier empilé est à droite.
            gauche = pile.pop()
            if jeton == "/" and droite == 0:
                raise ZeroDivisionError("Division par zéro.")
            pile.append(operations[jeton](gauche, droite))
        else:
            try:
                pile.append(Fraction(int(jeton)))
            except ValueError:
                raise ValueError(f"Jeton invalide : {jeton!r}.") from None
    if len(pile) != 1:
        raise ValueError("L'expression doit produire une seule valeur.")
    return pile[0]


if __name__ == "__main__":
    for expression in ["3 4 + 2 *", "7 2 -", "1 3 /", "2 3 4 * +"]:
        print(f"{expression:12} = {evaluer_postfixe(expression)}")
    for expression in ["3 +", "1 2", "4 0 /"]:
        try:
            evaluer_postfixe(expression)
        except (ValueError, ZeroDivisionError) as erreur:
            print(f"{expression:12} : {erreur}")
