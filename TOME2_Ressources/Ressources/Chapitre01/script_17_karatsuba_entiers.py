"""Script 1.17 : Implémentation simple de la multiplication de Karatsuba en Python."""

def karatsuba(x: int, y: int) -> int:
    """Multiplie deux entiers naturels par la méthode de Karatsuba."""
    if x < 10 or y < 10:
        return x * y

    n = max(len(str(x)), len(str(y)))
    m = n // 2
    base = 10**m
    haut_x, bas_x = divmod(x, base)
    haut_y, bas_y = divmod(y, base)

    p1 = karatsuba(haut_x, haut_y)
    p2 = karatsuba(bas_x, bas_y)
    p3 = karatsuba(haut_x + bas_x, haut_y + bas_y)
    return p1 * base**2 + (p3 - p1 - p2) * base + p2


if __name__ == "__main__":
    a, b = 1234, 5678
    print(f"{a} x {b} = {karatsuba(a, b)}")
    print("Résultat correct ?", karatsuba(a, b) == a * b)
