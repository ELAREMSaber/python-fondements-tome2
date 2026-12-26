"""Script 2.16 : Validation de trois familles de délimiteurs."""

def parentheses_equilibrees(expression):
    """Vérifie (), [] et {} ; les autres caractères sont ignorés."""
    correspondance = {")": "(", "]": "[", "}": "{"}
    ouvrants = set(correspondance.values())
    pile = []
    for caractere in expression:
        if caractere in ouvrants:
            pile.append(caractere)
        elif caractere in correspondance:
            if not pile or pile.pop() != correspondance[caractere]:
                return False
    return not pile

tests = ["a*(b+c)-{d/[e-(f+g)]}", "([)]", "((()", ")", "sans délimiteur", ""]


if __name__ == "__main__":
    for expression in tests:
        print(repr(expression), ":", parentheses_equilibrees(expression))
