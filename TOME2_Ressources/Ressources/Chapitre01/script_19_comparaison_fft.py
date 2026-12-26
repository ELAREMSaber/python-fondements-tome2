"""Script 1.19 : Comparaison répétée des FFT et mesure de leur écart numérique."""

from script_18_fft import fft

import numpy as np
from timeit import repeat


if __name__ == "__main__":
    generateur = np.random.default_rng(42)
    n = 2**12
    temps = np.arange(n) / n
    signal = np.sin(2 * np.pi * 50 * temps)
    signal += 0.5 * generateur.standard_normal(n)
    signal_complexe = [complex(x) for x in signal]

    resultat_pedagogique = np.asarray(fft(signal_complexe))
    resultat_numpy = np.fft.fft(signal)
    ecart_max = np.max(np.abs(resultat_pedagogique - resultat_numpy))
    norme_reference = np.max(np.abs(resultat_numpy))
    ecart_relatif = ecart_max / norme_reference
    assert np.allclose(resultat_pedagogique, resultat_numpy,
                       rtol=1e-10, atol=1e-10)

    repetitions = 5
    appels = 3
    duree_pedagogique = min(repeat(lambda: fft(signal_complexe),
                                  repeat=repetitions, number=appels)) / appels
    duree_numpy = min(repeat(lambda: np.fft.fft(signal),
                            repeat=repetitions, number=appels)) / appels

    print(f"Temps FFT pédagogique : {duree_pedagogique:.6f} s")
    print(f"Temps FFT NumPy       : {duree_numpy:.6f} s")
    print(f"Écart maximal         : {ecart_max:.2e}")
    print(f"Écart relatif         : {ecart_relatif:.2e}")
