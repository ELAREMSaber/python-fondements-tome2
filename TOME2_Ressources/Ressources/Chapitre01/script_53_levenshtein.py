"""Script 1.53 : Distance de Levenshtein par programmation dynamique."""

def distance_levenshtein(s, t, afficher_etapes=False):
    """
    Calcule la distance de Levenshtein entre s et t.
    - table[i][j] : coût minimal pour transformer s[:i] en t[:j]
    Opérations autorisées : insertion, suppression, substitution (coût 1).
    """
    m, n = len(s), len(t)
    # Construction de la table (m+1) x (n+1)
    table = [[0]*(n+1) for _ in range(m+1)]
    # Initialisation des bords
    for i in range(1, m+1):
        table[i][0] = i  # i suppressions
    for j in range(1, n+1):
        table[0][j] = j  # j insertions
    # Remplissage ascendant
    for i in range(1, m+1):
        for j in range(1, n+1):
            cout_sub = 0 if s[i-1] == t[j-1] else 1
            table[i][j] = min(table[i-1][j] + 1,   # suppression
                              table[i][j-1] + 1,   # insertion
                              table[i-1][j-1] + cout_sub)  # Remplace/copie.

    if afficher_etapes:
        print("Table des distances (lignes = s[:i], colonnes = t[:j])")
        largeur = max(2, len(str(max(m, n))))
        entete = "   " + " ".join(f"{c:>{largeur}}" for c in "#" + t)
        print(entete)
        for i in range(m + 1):
            etiquette = "#" if i == 0 else s[i - 1]
            valeurs = " ".join(f"{v:>{largeur}}" for v in table[i])
            print(f"{etiquette}  {valeurs}")

    return table[m][n], table

def reconstruire_alignement(s, t, table):
    """
    Reconstruit un alignement optimal à partir de la table.
    Retourne une liste d'actions : ('=', c), ('sub', c1, c2), ('ins', c),
    ('sup', c), lue de gauche à droite.
    """
    i, j = len(s), len(t)
    actions = []
    while i > 0 or j > 0:
        if i > 0 and table[i][j] == table[i-1][j] + 1:
            actions.append(("sup", s[i-1]))  # suppression de s[i-1]
            i -= 1
        elif j > 0 and table[i][j] == table[i][j-1] + 1:
            actions.append(("ins", t[j-1]))  # insertion de t[j-1]
            j -= 1
        else:
            # table[i][j] vient de table[i-1][j-1] + cout_sub
            if s[i-1] == t[j-1]:
                actions.append(("=", s[i-1]))  # caractère identique
            else:
                actions.append(("sub", s[i-1], t[j-1]))  # substitution
            i -= 1
            j -= 1
    actions.reverse()
    return actions

def verifier_alignement(s, t, actions, distance):
    """Vérifie que les actions transforment s en t avec le coût annoncé."""
    indice_s = 0
    resultat = []
    cout = 0

    for action in actions:
        operation = action[0]
        if operation == "=":
            if indice_s >= len(s) or s[indice_s] != action[1]:
                return False
            resultat.append(action[1])
            indice_s += 1
        elif operation == "sup":
            if indice_s >= len(s) or s[indice_s] != action[1]:
                return False
            indice_s += 1
            cout += 1
        elif operation == "ins":
            resultat.append(action[1])
            cout += 1
        elif operation == "sub":
            if indice_s >= len(s) or s[indice_s] != action[1]:
                return False
            resultat.append(action[2])
            indice_s += 1
            cout += 1
        else:
            return False

    return (indice_s == len(s) and "".join(resultat) == t
            and cout == distance)


# Exemple d'utilisation
if __name__ == "__main__":
    s = "intention"
    t = "execution"
    distance, table = distance_levenshtein(s, t, afficher_etapes=True)
    print(f"Distance de Levenshtein entre '{s}' et '{t}': {distance}")
    actions = reconstruire_alignement(s, t, table)
    print("Alignement optimal :")
    for action in actions:
        print(action)
    verification = verifier_alignement(s, t, actions, distance)
    print("Vérification de l'alignement :", verification)
    # Cas limites demandés dans l'énoncé.
    assert distance_levenshtein("", "abc")[0] == 3
    assert distance_levenshtein("abc", "")[0] == 3
