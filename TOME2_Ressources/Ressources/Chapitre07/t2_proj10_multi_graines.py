import numpy as np
from sklearn.linear_model import LinearRegression

SIGMA = 1.5
N_JOURS = 1000

def rmse(y: np.ndarray, y_pred: np.ndarray) -> float:
    """Racine de l'erreur quadratique moyenne."""
    return float(np.sqrt(np.mean((y - y_pred) ** 2)))

def evaluer_une_graine(graine: int) -> tuple[float, float, float]:
    """Retourne les RMSE de test : persistance, régression, signal exact."""
    rng = np.random.default_rng(seed=graine)
    t = np.arange(N_JOURS)
    signal = 15.0 + 10.0 * np.sin(2.0 * np.pi * t / 365.0) + 0.002 * t
    y = signal + rng.normal(0.0, SIGMA, size=N_JOURS)
    # Lignes 7, ..., N_JOURS - 1 : retards de 1 jour et de 7 jours.
    X = np.column_stack([y[6:-1], y[:-7]])
    cible, signal_cible = y[7:], signal[7:]
    n_train = int(0.8 * len(cible))
    modele = LinearRegression().fit(X[:n_train], cible[:n_train])
    return (rmse(cible[n_train:], X[n_train:, 0]),
        rmse(cible[n_train:], modele.predict(X[n_train:])),
        rmse(cible[n_train:], signal_cible[n_train:]))

def main() -> None:
    p, r, s = evaluer_une_graine(123)
    print(f'Graine 123 : persistance {p:.3f}, régression {r:.3f}, '
        f'signal exact {s:.3f}')
    resultats = np.array([evaluer_une_graine(g) for g in range(300)])
    moyenne = resultats.mean(axis=0)
    ecart = resultats.std(axis=0, ddof=1)
    noms = ['Persistance J-1', 'Régression linéaire', 'Signal exact']
    print('300 graines (moyenne +/- écart-type) :')
    for nom, m, e in zip(noms, moyenne, ecart, strict=True):
        print(f'{nom:<20} RMSE = {m:.3f} +/- {e:.3f}')
    print(f'Référence approchée : persistance {np.sqrt(2) * SIGMA:.3f}, '
        f'signal exact {SIGMA:.3f}')
    gain = resultats[:, 0] - resultats[:, 1]
    print(f'Gain de la régression sur la persistance : {gain.mean():.3f} '
        f'(minimum {gain.min():.3f}, '
        f'{100 * (gain > 0).mean():.0f} % des graines > 0)')
if __name__ == '__main__':
    main()
