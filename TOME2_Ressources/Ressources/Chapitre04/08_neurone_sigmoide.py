import numpy as np
import matplotlib.pyplot as plt


def neurone_lineaire(x, w, b):
    """
    Calcule le score affine z = x @ w + b, pour des réels finis.

    La fonction accepte :
    - un vecteur x de taille d pour une seule observation ;
    - une matrice x de taille n x d pour n observations.
    """
    if np.iscomplexobj(x) or np.iscomplexobj(w) or np.iscomplexobj(b):
        raise TypeError("Des valeurs réelles sont requises.")
    x = np.asarray(x, dtype=float)
    w = np.asarray(w, dtype=float)
    if x.ndim not in (1, 2) or w.ndim != 1 or x.shape[-1] != w.size:
        raise ValueError("Dimensions incompatibles pour x et w.")
    if not np.isscalar(b) or not np.isfinite(b):
        raise ValueError("Le biais doit être un réel fini.")
    if not np.isfinite(x).all() or not np.isfinite(w).all():
        raise ValueError("Les entrées et les poids doivent être finis.")
    with np.errstate(over="raise", invalid="raise"):
        return x @ w + b


def sigmoide(z):
    """Calcule la sigmoïde sans exponentielle d'un grand nombre positif."""
    if np.iscomplexobj(z):
        raise TypeError("Les scores doivent être réels.")
    z = np.asarray(z, dtype=float)
    if not np.isfinite(z).all():
        raise ValueError("Les scores doivent être des réels finis.")
    resultat = np.empty_like(z)
    positifs = z >= 0
    resultat[positifs] = 1.0 / (1.0 + np.exp(-z[positifs]))
    exponentielle = np.exp(z[~positifs])
    resultat[~positifs] = exponentielle / (1.0 + exponentielle)
    return float(resultat) if resultat.ndim == 0 else resultat


def neurone_sigmoide(x, w, b):
    """Calcule la sortie sigmoïde d'un neurone artificiel."""
    z = neurone_lineaire(x, w, b)
    return sigmoide(z)


# -------------------------------------------------------------------
# (1) Exemple sur une observation de dimension d = 3
# -------------------------------------------------------------------

x = np.array([2.0, -1.0, 0.5])
w = np.array([0.8, -0.4, 1.2])
b = -0.3

z = neurone_lineaire(x, w, b)
activation = neurone_sigmoide(x, w, b)

print(f"z = {z:.3f}")
print(f"sigma(z) = {activation:.3f}")


# -------------------------------------------------------------------
# (2) Visualisation de la fonction sigmoïde
# -------------------------------------------------------------------

# Points d'entrée pour un neurone à une seule variable
x_1d = np.linspace(-5.0, 5.0, 200)

# Mise sous forme de matrice colonne : 200 observations, 1 variable
x_colonne = x_1d.reshape(-1, 1)

# Poids et biais du neurone unidimensionnel
w_1d = np.array([1.0])
b_1d = 0.0

# Combinaison affine puis activation
z_1d = neurone_lineaire(x_colonne, w_1d, b_1d)
activation_1d = sigmoide(z_1d)

# Tracé de la sigmoïde
plt.figure()
plt.plot(
    z_1d,
    activation_1d,
    color="black",
    linewidth=2.0,
    label="sigma(z)"
)

plt.axhline(0.0, color="black", linestyle=":", linewidth=1.0)
plt.axhline(1.0, color="black", linestyle=":", linewidth=1.0)
plt.axvline(0.0, color="black", linestyle="--", linewidth=1.0)

plt.xlabel("z")
plt.ylabel("sigma(z)")
plt.title("Fonction d'activation sigmoïde")
plt.ylim(-0.05, 1.05)
plt.legend()
plt.tight_layout()
plt.savefig("T2_DL_Sol_Ex1_sigmoide.pdf", bbox_inches="tight")
plt.show()
