"""Logique de la calculatrice, indépendante de toute interface graphique."""
import math

OPERATIONS = {"+": lambda a, b: a + b, "-": lambda a, b: a - b,
              "*": lambda a, b: a * b, "/": lambda a, b: a / b}

class ErreurCalcul(ValueError):
    """Erreur dont le message est destiné à l'utilisateur."""

def lire_nombre(texte):
    """Convertit une saisie en réel fini ; la virgule décimale est admise."""
    texte = texte.strip().replace(",", ".")
    if not texte:
        raise ErreurCalcul("Saisissez un nombre.")
    try:
        valeur = float(texte)
    except ValueError:
        raise ErreurCalcul(f"« {texte} » n'est pas un nombre.") from None
    if not math.isfinite(valeur):
        raise ErreurCalcul("Saisissez un nombre fini.")
    return valeur

class Calculatrice:
    """État d'un calcul à deux opérandes : saisie, opérande, opérateur."""

    def __init__(self):
        self.effacer()

    def effacer(self):
        """Remet à zéro la saisie et le calcul en attente."""
        self.saisie = ""
        self.premier_nombre = None
        self.operation = None
        self.nouvelle_saisie = False

    def ajouter_caractere(self, caractere):
        """Complète la saisie, ou en commence une après un résultat."""
        if self.nouvelle_saisie:
            self.saisie = ""
            self.nouvelle_saisie = False
        self.saisie += caractere

    def choisir_operation(self, symbole):
        """Mémorise le premier opérande, ou corrige l'opérateur choisi."""
        if self.operation is not None:
            if self.saisie.strip():
                raise ErreurCalcul(
                    "Terminez ce calcul avec =, ou effacez-le.")
            self.operation = symbole
            return
        self.premier_nombre = lire_nombre(self.saisie)
        self.operation = symbole
        self.saisie = ""
        self.nouvelle_saisie = False

    def calculer(self):
        """Effectue l'opération ; une erreur laisse l'état intact."""
        if self.operation is None:
            raise ErreurCalcul("Choisissez une opération.")
        second_nombre = lire_nombre(self.saisie)
        if self.operation == "/" and second_nombre == 0:
            raise ErreurCalcul("Division par zéro.")
        operation = OPERATIONS[self.operation]
        resultat = operation(self.premier_nombre, second_nombre)
        if not math.isfinite(resultat):
            raise ErreurCalcul(
                "Le résultat dépasse la capacité des flottants.")
        self.saisie = f"{resultat + 0.0:.12g}"  # + 0.0 remplace -0.0 par 0.0
        self.premier_nombre = None
        self.operation = None
        self.nouvelle_saisie = True

    def description(self):
        """Calcul en attente, par exemple « 12 + », ou chaîne vide."""
        if self.operation is None:
            return ""
        return f"{self.premier_nombre:.12g} {self.operation}"
