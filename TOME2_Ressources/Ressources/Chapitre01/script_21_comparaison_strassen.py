"""Script 1.21 : Comparaison répétée de Strassen et du produit matriciel NumPy."""

from script_20_strassen import strassen

import numpy as np
from timeit import repeat


if __name__ == "__main__":
    generateur = np.random.default_rng(42)
    n = 32  # Augmenter progressivement : cette version est coûteuse.
    a = generateur.standard_normal((n, n))
    b = generateur.standard_normal((n, n))

    produit_strassen = strassen(a, b)
    produit_numpy = a @ b
    ecart_max = np.max(np.abs(produit_strassen - produit_numpy))
    ecart_relatif = (np.linalg.norm(produit_strassen - produit_numpy, ord="fro")
                     / np.linalg.norm(produit_numpy, ord="fro"))
    assert np.allclose(produit_strassen, produit_numpy,
                       rtol=1e-10, atol=1e-10)

    duree_strassen = min(repeat(lambda: strassen(a, b),
                               repeat=3, number=1))
    appels_numpy = 100
    duree_numpy = min(repeat(lambda: a @ b,
                            repeat=3, number=appels_numpy)) / appels_numpy
    print(f"Temps Strassen : {duree_strassen:.6f} s")
    print(f"Temps NumPy    : {duree_numpy:.6f} s")
    print(f"Écart maximal  : {ecart_max:.2e}")
    print(f"Écart relatif  : {ecart_relatif:.2e}")
