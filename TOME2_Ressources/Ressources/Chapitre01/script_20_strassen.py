"""Script 1.20 : Implémentation pédagogique de l'algorithme de Strassen en Python."""

import numpy as np

def strassen(a, b):
    """Multiplie deux tableaux carrés de même taille, puissance de 2."""
    a, b = np.asarray(a), np.asarray(b)
    if a.ndim != 2 or b.ndim != 2:
        raise ValueError("Deux tableaux à deux dimensions sont requis.")
    n = a.shape[0]
    if n == 0 or a.shape != (n, n) or b.shape != (n, n):
        raise ValueError("Les matrices doivent être carrées et de même "
                         "taille.")
    if n & (n - 1):
        raise ValueError("La taille doit être une puissance de 2.")
    if a.dtype.kind not in "iufc" or b.dtype.kind not in "iufc":
        raise TypeError("Des tableaux d'entiers, de réels ou de complexes "
                        "sont requis.")
    # Harmoniser les types avant les additions et les soustractions de blocs.
    type_calcul = np.result_type(a.dtype, b.dtype)
    a = a.astype(type_calcul, copy=False)
    b = b.astype(type_calcul, copy=False)
    if n == 1:
        return a * b

    k = n // 2
    a11, a12 = a[:k, :k], a[:k, k:]
    a21, a22 = a[k:, :k], a[k:, k:]
    b11, b12 = b[:k, :k], b[:k, k:]
    b21, b22 = b[k:, :k], b[k:, k:]

    p1 = strassen(a11 + a22, b11 + b22)
    p2 = strassen(a21 + a22, b11)
    p3 = strassen(a11, b12 - b22)
    p4 = strassen(a22, b21 - b11)
    p5 = strassen(a11 + a12, b22)
    p6 = strassen(a21 - a11, b11 + b12)
    p7 = strassen(a12 - a22, b21 + b22)

    c11 = p1 + p4 - p5 + p7
    c12 = p3 + p5
    c21 = p2 + p4
    c22 = p1 - p2 + p3 + p6
    haut = np.hstack((c11, c12))
    bas = np.hstack((c21, c22))
    return np.vstack((haut, bas))


if __name__ == "__main__":
    a = np.array([[1, 2], [3, 4]], dtype=np.int64)
    b = np.array([[5, 6], [7, 8]], dtype=np.int64)
    produit = strassen(a, b)
    print("Produit Strassen :")
    print(produit)
    print("Résultats identiques ?", np.array_equal(a @ b, produit))
