"""Script 2.48 : Index inversé avec règles de normalisation explicites et résultats indépendants."""

import re
import unicodedata



def normaliser(texte):
    """Extrait les mots selon la convention simplifiée de l'exercice."""
    if not isinstance(texte, str):
        raise TypeError("Le texte doit être une chaîne.")
    texte = unicodedata.normalize("NFKD", texte).casefold()
    texte = texte.replace("œ", "oe").replace("æ", "ae")
    texte = unicodedata.normalize("NFKD", texte)
    texte = "".join(c for c in texte if unicodedata.category(c)[0] != "M")
    return re.findall(r"[a-z0-9]+", texte)

def construire_index(documents):
    """Associe chaque mot normalisé à un ensemble d'identifiants."""
    index = {}
    for identifiant, contenu in documents.items():
        if type(identifiant) is not int:
            raise TypeError("Chaque identifiant de document doit être un "
                            "entier.")
        for mot in normaliser(contenu):
            index.setdefault(mot, set()).add(identifiant)
    return index

def rechercher_un_mot(index, requete):
    """Copie le résultat ; exige un seul mot après normalisation."""
    mots = normaliser(requete)
    if len(mots) != 1:
        raise ValueError("La requête doit contenir exactement un mot "
                         "normalisé.")
    return set(index.get(mots[0], set()))

def rechercher_tous(index, requete):
    """Cherche tous les mots ; une requête vide renvoie set()."""
    mots = set(normaliser(requete))
    if not mots:
        return set()
    ensembles = [index.get(mot, set()) for mot in mots]
    ensembles.sort(key=len)
    resultat = ensembles[0].copy()
    for documents in ensembles[1:]:
        resultat.intersection_update(documents)
        if not resultat:
            break
    return resultat

def rechercher_au_moins_un(index, requete):
    """Renvoie les documents contenant au moins un mot de la requête."""
    resultat = set()
    for mot in set(normaliser(requete)):
        resultat.update(index.get(mot, set()))
    return resultat


if __name__ == "__main__":
    corpus = {1: "Python pour les débutants : introduction et bases.",
              2: "Indexation de documents : bases et bonnes pratiques.",
              3: "Structures de données en Python, tables de hachage et listes.",
              4: "Cours avancé : graphes, arbres, Dijkstra.",
              5: "Le cœur du modèle."}
    index = construire_index(corpus)
    print(sorted(rechercher_un_mot(index, "bases")))
    print(sorted(rechercher_tous(index, "python bases")))
    print(sorted(rechercher_au_moins_un(index, "python hachage")))
    print(sorted(rechercher_tous(index, "arbres dijkstra")))
    print(sorted(rechercher_un_mot(index, "coeur")))
    resultat = rechercher_un_mot(index, "bases")
    resultat.clear()
    assert rechercher_un_mot(index, "bases") == {1, 2}
