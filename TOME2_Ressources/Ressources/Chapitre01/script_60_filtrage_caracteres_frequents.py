"""Script 1.60 : Filtrage par fréquence avec perte irréversible de caractères."""

from collections import Counter

def filtrer_caracteres_frequents(texte, k):
    """Garde les occurrences d'au plus k caractères distincts fréquents."""
    if type(k) is not int or k < 0:
        raise ValueError("k doit être un entier naturel.")
    frequences = Counter(texte)
    # À égalité, l'ordre de première apparition départage les caractères.
    caracteres_gardes = {c for c, _ in frequences.most_common(k)}
    texte_filtre = "".join(c for c in texte if c in caracteres_gardes)
    reduction = 1 - len(texte_filtre) / len(texte) if texte else 0.0
    return texte_filtre, reduction


if __name__ == "__main__":
    texte = "Bonjour, ceci est un exemple de compression simple."
    resultat, reduction = filtrer_caracteres_frequents(texte, 5)
    print("Texte filtré :", repr(resultat))
    print(f"Réduction du nombre de caractères : {reduction:.2%}")
