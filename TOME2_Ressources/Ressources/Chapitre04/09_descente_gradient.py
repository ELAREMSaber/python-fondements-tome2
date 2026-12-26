import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# --------------------------------------------------------------------
# (1) Lecture des données de régression linéaire
# --------------------------------------------------------------------
tableau = pd.read_csv("donnees_regression_simple.csv")

x = tableau["x"].values
y = tableau["y"].values
nombre_observations = x.size
if nombre_observations < 2 or not np.isfinite(x).all() or not np.isfinite(y).all():
    raise ValueError("Au moins deux observations finies sont requises.")
if x.min() == x.max():
    raise ValueError("Des abscisses distinctes sont nécessaires pour identifier w et b.")

# --------------------------------------------------------------------
# (2) Initialisation des paramètres du modèle
#     Modèle : predictions = w * x + b
# --------------------------------------------------------------------
generateur = np.random.default_rng(seed=0)
w = generateur.normal(loc=0.0, scale=1.0)
b = generateur.normal(loc=0.0, scale=1.0)

print(f"Initialisation : w = {w:.3f}, b = {b:.3f}")

# Hyperparamètres de la descente de gradient
eta = 0.05          # pas d'apprentissage
n_iterations = 200  # nombre de mises à jour

# Contrôle du pas à partir de la hessienne du coût quadratique
matrice_modele = np.column_stack((x, np.ones_like(x)))
parametres_mc, _, rang, _ = np.linalg.lstsq(matrice_modele, y, rcond=None)
if rang != 2:
    raise ValueError("La matrice du modèle est numériquement de rang insuffisant.")
hessienne = 2.0 * matrice_modele.T @ matrice_modele / x.size
if not np.isfinite(hessienne).all():
    raise ValueError("La hessienne calculée doit être finie.")
valeurs_propres = np.linalg.eigvalsh(hessienne)
if valeurs_propres[0] <= 0.0:
    raise ValueError("La hessienne calculée doit être définie positive.")
borne_pas = 2.0 / valeurs_propres[-1]
if not 0.0 < eta < borne_pas:
    raise ValueError("Pas incompatible avec la borne de convergence.")

historique_pertes = []

# --------------------------------------------------------------------
# (3) Boucle de descente sur toutes les observations
# --------------------------------------------------------------------
for iteration in range(n_iterations + 1):
    # La perte et les paramètres affichés correspondent au même état.
    predictions = w * x + b
    erreur = predictions - y
    perte = np.mean(erreur**2)
    historique_pertes.append(perte)

    if iteration % 10 == 0:
        print(f"Itération {iteration:3d} : perte = {perte:.4f}, "
              f"w = {w:.3f}, b = {b:.3f}")

    if iteration < n_iterations:
        grad_w = 2.0 * np.mean(erreur * x)
        grad_b = 2.0 * np.mean(erreur)
        w -= eta * grad_w
        b -= eta * grad_b

print(f"\nParamètres finaux : w = {w:.3f}, b = {b:.3f}")
print(f"Perte finale       : {historique_pertes[-1]:.4f}")

# Référence indépendante : résolution par moindres carrés
ecart_mc = np.linalg.norm(np.array([w, b]) - parametres_mc)
print(f"Moindres carrés    : w = {parametres_mc[0]:.3f}, "
      f"b = {parametres_mc[1]:.3f}")
print(f"Écart aux moindres carrés : {ecart_mc:.2e}")

# --------------------------------------------------------------------
# (4) Évolution de la perte en fonction des itérations
# --------------------------------------------------------------------
plt.figure()
plt.plot(historique_pertes, color="black", linewidth=1.5)
plt.xlabel("Itération")
plt.ylabel("Perte quadratique moyenne")
plt.title("Descente de gradient sur un modèle linéaire")
plt.tight_layout()
plt.savefig("T2_DL_Sol_Ex2_loss.pdf", bbox_inches="tight")
plt.show()

# --------------------------------------------------------------------
# (5) Nuage de points et droite ajustée
# --------------------------------------------------------------------
plt.figure()
plt.scatter(x, y, label="Données", s=20,
            facecolors="white", edgecolors="black")

# Droite ajustée
x_ligne = np.linspace(x.min(), x.max(), 100)
y_ligne = w * x_ligne + b

plt.plot(
    x_ligne,
    y_ligne,
    label="Modèle ajusté $y = w x + b$",
    color="black",
    linestyle="--",
    linewidth=2.0,
)

plt.xlabel("x")
plt.ylabel("y")
plt.title("Ajustement linéaire par descente de gradient")
plt.legend()
plt.tight_layout()
plt.savefig("T2_DL_Sol_Ex2_fit.pdf", bbox_inches="tight")
plt.show()
