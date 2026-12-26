"""Script 1.48 : Multiplication de grands entiers par Karatsuba et méthode classique."""

def _sans_zeros(chaine):
    """Supprime les zéros en tête d'une chaîne décimale déjà validée."""
    return chaine.lstrip("0") or "0"

def _normaliser_entier(chaine):
    """Valide une représentation décimale ASCII non signée."""
    if not isinstance(chaine, str):
        raise TypeError("Une chaîne décimale est attendue.")
    if not chaine or any(c < "0" or c > "9" for c in chaine):
        raise ValueError("La chaîne doit contenir uniquement les chiffres "
                         "0 à 9.")
    return _sans_zeros(chaine)

def addition_chaines(a, b):
    """Additionne deux chaînes décimales non signées déjà validées."""
    i, j = len(a) - 1, len(b) - 1
    retenue = 0
    chiffres = []
    while i >= 0 or j >= 0 or retenue:
        chiffre_a = ord(a[i]) - ord("0") if i >= 0 else 0
        chiffre_b = ord(b[j]) - ord("0") if j >= 0 else 0
        somme = chiffre_a + chiffre_b + retenue
        chiffres.append(str(somme % 10))
        retenue = somme // 10
        i -= 1
        j -= 1
    return _sans_zeros("".join(reversed(chiffres)))

def soustraction_chaines(a, b):
    """Calcule a - b pour deux chaînes validées vérifiant a >= b."""
    a, b = _sans_zeros(a), _sans_zeros(b)
    if (len(a), a) < (len(b), b):
        raise ValueError("La différence doit être positive ou nulle.")
    i, j = len(a) - 1, len(b) - 1
    retenue = 0
    chiffres = []
    while i >= 0:
        chiffre_a = ord(a[i]) - ord("0")
        chiffre_b = ord(b[j]) - ord("0") if j >= 0 else 0
        difference = chiffre_a - chiffre_b - retenue
        retenue = int(difference < 0)
        if difference < 0:
            difference += 10
        chiffres.append(str(difference))
        i -= 1
        j -= 1
    return _sans_zeros("".join(reversed(chiffres)))

def decalage_decimal(a, nombre_zeros):
    """Multiplie une chaîne canonique par 10**nombre_zeros."""
    return "0" if a == "0" else a + "0" * nombre_zeros

def multiplication_classique(a, b):
    """Multiplie deux chaînes décimales non signées, chiffre par chiffre."""
    a, b = _normaliser_entier(a), _normaliser_entier(b)
    if a == "0" or b == "0":
        return "0"
    n, m = len(a), len(b)
    chiffres = [0] * (n + m)
    for i in range(n - 1, -1, -1):
        chiffre_a = ord(a[i]) - ord("0")
        retenue = 0
        for j in range(m - 1, -1, -1):
            chiffre_b = ord(b[j]) - ord("0")
            somme = chiffre_a * chiffre_b + chiffres[i + j + 1] + retenue
            chiffres[i + j + 1] = somme % 10
            retenue = somme // 10
        chiffres[i] += retenue
    return _sans_zeros("".join(str(c) for c in chiffres))

def karatsuba(a, b, seuil=64):
    """Multiplie deux chaînes décimales ; seuil fixe le cas de base."""
    if type(seuil) is not int or seuil < 1:
        raise ValueError("Le seuil doit être un entier strictement positif.")
    a, b = _normaliser_entier(a), _normaliser_entier(b)
    if a == "0" or b == "0":
        return "0"
    if len(a) <= seuil or len(b) <= seuil:
        return multiplication_classique(a, b)

    n = max(len(a), len(b))
    a, b = a.zfill(n), b.zfill(n)
    m = n // 2
    haut_a, bas_a = a[:-m], a[-m:]
    haut_b, bas_b = b[:-m], b[-m:]

    haut = karatsuba(haut_a, haut_b, seuil)
    bas = karatsuba(bas_a, bas_b, seuil)
    produit_sommes = karatsuba(addition_chaines(haut_a, bas_a),
                               addition_chaines(haut_b, bas_b), seuil)
    # produit_sommes - haut - bas = haut_a * bas_b + bas_a * haut_b >= 0.
    milieu = soustraction_chaines(soustraction_chaines(produit_sommes,
                                                      haut), bas)
    return addition_chaines(addition_chaines(
        decalage_decimal(haut, 2 * m), decalage_decimal(milieu, m)), bas)


if __name__ == "__main__":
    import random
    from timeit import repeat

    print(karatsuba("0", "123456"))      # 0
    print(karatsuba("12345", "6789"))    # 83810205
    a = "123456789012345678901234567890"
    b = "987654321098765432109876543210"
    # Ce seuil force effectivement une décomposition récursive.
    assert karatsuba(a, b, seuil=8) == multiplication_classique(a, b)
    assert karatsuba(a, b, seuil=8) == str(int(a) * int(b))

    generateur = random.Random(42)
    for taille in (64, 128, 256):
        a = "1" + "".join(str(generateur.randrange(10))
                          for _ in range(taille - 1))
        b = "7" + "".join(str(generateur.randrange(10))
                          for _ in range(taille - 1))
        assert karatsuba(a, b) == multiplication_classique(a, b)
        duree_classique = min(repeat(lambda: multiplication_classique(a, b),
                                     repeat=3, number=1))
        duree_karatsuba = min(repeat(lambda: karatsuba(a, b),
                                   repeat=3, number=1))
        print(f"{taille} chiffres : classique={duree_classique:.3e} s, "
              f"Karatsuba={duree_karatsuba:.3e} s")
