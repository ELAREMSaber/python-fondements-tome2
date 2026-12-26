"""Script 1.18 : Implémentation pédagogique de la FFT (Cooley–Tukey) en Python."""

import cmath

def fft(signal):
    """Calcule la DFT pour une longueur non nulle, puissance de 2."""
    n = len(signal)
    if n == 0 or n & (n - 1):
        raise ValueError("La longueur doit être une puissance de 2 non "
                         "nulle.")
    if n == 1:
        return [complex(signal[0])]

    pairs = fft(signal[0::2])
    impairs = fft(signal[1::2])
    resultat = [0j] * n
    for k in range(n // 2):
        terme = cmath.exp(-2j * cmath.pi * k / n) * impairs[k]
        resultat[k] = pairs[k] + terme
        resultat[k + n // 2] = pairs[k] - terme
    return resultat


if __name__ == "__main__":
    donnees = [0, 1, 2, 3]
    print(fft(donnees))
