import numpy as np
import pandas as pd

tableau = pd.read_csv("donnees_perceptron.csv")
x = tableau[["x1", "x2"]].to_numpy()
y = 2 * tableau["classe"].to_numpy() - 1  # Étiquettes -1 et +1.

w = np.zeros(2)
b = 0.0
corrections = 0
for passage in range(1, 1001):
    erreurs = 0
    for xi, yi in zip(x, y, strict=True):
        if yi * (xi @ w + b) <= 0:  # Inclut les points sur la frontière.
            w += yi * xi
            b += yi
            erreurs += 1
    corrections += erreurs
    print(f"Passage {passage} : {erreurs} correction(s)")
    if erreurs == 0:
        break
else:
    raise RuntimeError("La limite de mille passages est atteinte.")
print(f"Total : {corrections} corrections, w = {np.round(w, 3)}, b = {b:.1f}")

# Borne obtenue avec la droite de contrôle x1 + x2 = 0.
x_augmente = np.column_stack([x, np.ones(len(x))])
rayon = np.max(np.linalg.norm(x_augmente, axis=1))
u = np.array([1.0, 1.0, 0.0]) / np.sqrt(2.0)
marge = np.min(y * (x_augmente @ u))
if marge <= 0.0:
    raise ValueError("La droite de contrôle ne sépare pas ces données.")
print(f"R = {rayon:.3f}, marge = {marge:.4f}, "
      f"borne (R/marge)^2 = {(rayon / marge) ** 2:.0f}")

# Marge du séparateur appris, normalisé dans le même espace augmenté.
u_appris = np.r_[w, b]
u_appris /= np.linalg.norm(u_appris)
marge_apprise = np.min(y * (x_augmente @ u_appris))
print(f"Marge apprise = {marge_apprise:.4f}, "
      f"borne associée = {(rayon / marge_apprise) ** 2:.0f}")

# Représentation de la droite apprise et des observations.
import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(6.4, 4.2))
ax.scatter(x[y == -1, 0], x[y == -1, 1], marker="o",
           facecolors="white", edgecolors="black", label="Classe -1")
ax.scatter(x[y == 1, 0], x[y == 1, 1], marker="x",
           color="black", label="Classe +1")
abscisses = np.linspace(x[:, 0].min() - 0.2, x[:, 0].max() + 0.2, 200)
ordonnees = np.linspace(x[:, 1].min() - 0.2, x[:, 1].max() + 0.2, 200)
grille_x, grille_y = np.meshgrid(abscisses, ordonnees)
score = w[0] * grille_x + w[1] * grille_y + b
ax.contour(grille_x, grille_y, score, levels=[0.0], colors="black")
ax.plot([], [], color="black", label="Droite apprise")
ax.set(xlabel="x1", ylabel="x2", title="Règle du perceptron : huit corrections")
ax.legend()
fig.tight_layout()
fig.savefig("T2_DL_Sol_Ex3_perceptron.pdf", bbox_inches="tight")
plt.show()
