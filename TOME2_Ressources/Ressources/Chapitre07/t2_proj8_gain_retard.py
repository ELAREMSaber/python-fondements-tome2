import numpy as np

PAS = 0.1
FREQUENCE = 0.5

def gain_theorique(n: int, f: float = FREQUENCE, pas: float = PAS) -> float:
    """Gain de la moyenne glissante causale de n points."""
    if type(n) is not int or n < 1:
        raise ValueError("n doit être un entier strictement positif.")
    if not np.isfinite(f) or not np.isfinite(pas) or pas <= 0:
        raise ValueError("Fréquence finie et pas positif fini requis.")
    cycles = f * pas
    if not np.isfinite(cycles):
        raise ValueError("Le produit fréquence-pas doit être fini.")
    cycles = cycles - np.rint(cycles)
    return float(abs(np.sinc(n * cycles) / np.sinc(cycles)))

def mesurer(n: int) -> tuple[float, float]:
    """Mesure gain et retard sur une sinusoïde, en régime établi."""
    t = np.arange(0.0, 60.0, PAS)
    entree = np.sin(2.0 * np.pi * FREQUENCE * t)
    noyau = np.ones(n) / n
    sortie = np.convolve(entree, noyau)[:len(t)]
    t_utile = t[n:]
    base = np.column_stack([np.sin(2.0 * np.pi * FREQUENCE * t_utile),
        np.cos(2.0 * np.pi * FREQUENCE * t_utile)])
    a, b = np.linalg.lstsq(base, sortie[n:], rcond=None)[0]
    gain = float(np.hypot(a, b))
    retard = float(-np.arctan2(b, a) / (2.0 * np.pi * FREQUENCE))
    return gain, retard

def main() -> None:
    print('  N   gain théorique   gain mesuré   retard (N-1)*pas/2   '
        'retard mesuré')
    for n in (5, 15):
        gain, retard = mesurer(n)
        print(f'{n:3d}   {gain_theorique(n):14.3f}   {gain:11.3f}   '
            f'{(n - 1) * PAS / 2:17.2f} s   {retard:10.2f} s')
    bruit = 0.1
    print('Écart-type du bruit après lissage (bruit blanc de 0,1) :',
        ', '.join(f'N = {n} : {bruit / np.sqrt(n):.3f}' for n in (5, 15)))
if __name__ == '__main__':
    main()
