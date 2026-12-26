import numpy as np
from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

def initialiser(d_entree, d_cachee, generateur):
    """Poids aléatoires de faible amplitude, biais nuls."""
    return {"W1": generateur.normal(0.0, 1.0 / np.sqrt(d_entree),
                                    size=(d_cachee, d_entree)),
            "b1": np.zeros(d_cachee),
            "W2": generateur.normal(0.0, 1.0 / np.sqrt(d_cachee),
                                    size=(1, d_cachee)),
            "b2": np.zeros(1)}

def passage_avant(p, x):
    """x : (N, d). Renvoie les probabilités (N,) et les intermédiaires."""
    z1 = x @ p["W1"].T + p["b1"]          # (N, H)
    h1 = np.tanh(z1)
    z2 = h1 @ p["W2"].T + p["b2"]          # (N, 1)
    proba = np.exp(-np.logaddexp(0.0, -z2[:, 0]))
    return proba, h1

def perte(p, x, y):
    """Entropie croisée moyenne, calculée à partir des scores."""
    z2 = np.tanh(x @ p["W1"].T + p["b1"]) @ p["W2"].T + p["b2"]
    z2 = z2[:, 0]
    # Entropie croisée pour des étiquettes égales à 0 ou 1.
    return np.mean(np.logaddexp(0.0, (1.0 - 2.0 * y) * z2))

def gradients(p, x, y):
    """Rétropropagation : gradients de la perte moyenne."""
    n = len(y)
    proba, h1 = passage_avant(p, x)
    delta2 = (proba - y)[:, None] / n           # dL/dz2, (N, 1)
    delta1 = (delta2 @ p["W2"]) * (1.0 - h1**2)  # dL/dz1, (N, H)
    return {"W2": delta2.T @ h1, "b2": delta2.sum(axis=0),
            "W1": delta1.T @ x, "b1": delta1.sum(axis=0)}

# Données : même jeu et même découpage que dans le cours.
x, y = make_moons(n_samples=500, noise=0.2, random_state=42)
x_app, x_test, y_app, y_test = train_test_split(
    x, y, test_size=0.2, random_state=42, stratify=y)
normalisation = StandardScaler().fit(x_app)
x_app, x_test = normalisation.transform(x_app), normalisation.transform(x_test)

generateur = np.random.default_rng(0)
parametres = initialiser(2, 16, generateur)

# Contrôle des gradients par différences finies centrées.
analytiques = gradients(parametres, x_app, y_app)
ecart_max = 0.0
pas = 1e-6
for nom, tableau in parametres.items():
    for indice in np.ndindex(tableau.shape):
        sauvegarde = tableau[indice]
        tableau[indice] = sauvegarde + pas
        perte_plus = perte(parametres, x_app, y_app)
        tableau[indice] = sauvegarde - pas
        perte_moins = perte(parametres, x_app, y_app)
        tableau[indice] = sauvegarde
        numerique = (perte_plus - perte_moins) / (2 * pas)
        analytique = analytiques[nom][indice]
        if not np.isclose(analytique, numerique, rtol=1e-4, atol=1e-8):
            raise AssertionError("Échec du contrôle des gradients.")
        ecart = abs(numerique - analytique)
        ecart_max = max(ecart_max, ecart / max(1e-8, abs(numerique)))
print(f"Écart relatif maximal des gradients : {ecart_max:.1e}")

# Descente de gradient sur l'ensemble complet.
eta = 0.5
print(f"Époque {0:4d} : perte = {perte(parametres, x_app, y_app):.4f}")
for epoque in range(1, 3001):
    for nom, gradient in gradients(parametres, x_app, y_app).items():
        parametres[nom] -= eta * gradient
    if epoque % 1000 == 0:
        print(f"Époque {epoque:4d} : "
              f"perte = {perte(parametres, x_app, y_app):.4f}")

proba_test, _ = passage_avant(parametres, x_test)
exactitude = np.mean((proba_test >= 0.5) == y_test)
print(f"Exactitude sur le test : {exactitude:.3f}")
