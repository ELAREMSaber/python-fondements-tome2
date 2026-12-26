from calculatrice_logique import Calculatrice, ErreurCalcul

def appuyer(calculatrice, touches):
    """Simule une suite de boutons et renvoie la saisie affichée."""
    for touche in touches:
        if touche == "=":
            calculatrice.calculer()
        elif touche in "+-*/":
            calculatrice.choisir_operation(touche)
        else:
            calculatrice.ajouter_caractere(touche)
    return calculatrice.saisie

def erreur_attendue(calculatrice, touches, message):
    """Vérifie qu'une suite de touches lève l'erreur annoncée."""
    try:
        appuyer(calculatrice, touches)
    except ErreurCalcul as erreur:
        assert str(erreur) == message, erreur
    else:
        raise AssertionError(f"aucune erreur pour {touches!r}")

# Cas nominaux.
assert appuyer(Calculatrice(), "12+3=") == "15"
assert appuyer(Calculatrice(), "0.1+0.2=") == "0.3"
assert appuyer(Calculatrice(), "8+*2=") == "16"   # opérateur corrigé
calculatrice = Calculatrice()
assert appuyer(calculatrice, "6*7=") == "42"
assert appuyer(calculatrice, "-2=") == "40"       # le résultat est réutilisé
assert appuyer(calculatrice, "5") == "5"          # un chiffre recommence

# Erreurs : message lisible, calcul en attente conservé.
calculatrice = Calculatrice()
erreur_attendue(calculatrice, "7/0=", "Division par zéro.")
assert calculatrice.description() == "7 /"
calculatrice.saisie = "2"                          # correction au clavier
assert appuyer(calculatrice, "=") == "3.5"
erreur_attendue(Calculatrice(), "5-=", "Saisissez un nombre.")
erreur_attendue(Calculatrice(), "=", "Choisissez une opération.")
erreur_attendue(Calculatrice(), "1..2+", "« 1..2 » n'est pas un nombre.")
erreur_attendue(Calculatrice(), "1+2+",
                "Terminez ce calcul avec =, ou effacez-le.")
calculatrice = Calculatrice()
calculatrice.saisie = "1e308"
erreur_attendue(calculatrice, "*10=",
                "Le résultat dépasse la capacité des flottants.")

# Zéro signé : 0 fois (-1) vaut -0.0 en flottant, affiché « 0 ».
calculatrice = Calculatrice()
appuyer(calculatrice, "0*")
calculatrice.saisie = "-1"
assert appuyer(calculatrice, "=") == "0"
print("Toutes les vérifications de la calculatrice sont satisfaites.")
