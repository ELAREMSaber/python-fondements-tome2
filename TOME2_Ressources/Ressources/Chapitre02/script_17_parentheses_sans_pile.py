"""Script 2.17 : Validation par suppressions successives de paires."""

from script_16_parentheses_pile import tests


def parentheses_equilibrees_sans_pile(expression):
    """Réduit les paires adjacentes ; coût quadratique dans le pire cas."""
    reste = "".join(c for c in expression if c in "()[]{}")
    while True:
        reduit = reste.replace("()", "").replace("[]", "").replace("{}", "")
        if reduit == reste:
            return reduit == ""
        reste = reduit


if __name__ == "__main__":
    for expression in tests:
        print(repr(expression), ":",
              parentheses_equilibrees_sans_pile(expression))
