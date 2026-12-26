import numpy as np
import pandas as pd

from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler


def creer_modele(alpha, graine, effectif):
    """Construit un réseau entraîné par lots contenant toutes les données."""
    return make_pipeline(StandardScaler(),
        MLPClassifier(hidden_layer_sizes=(100, 100), activation="relu",
            solver="adam", learning_rate_init=0.01, alpha=alpha,
            batch_size=effectif, max_iter=1500, random_state=graine))


# Les 400 observations déjà étudiées constituent le développement.
tableau = pd.read_csv("donnees_deux_lunes.csv")
x = tableau[["x1", "x2"]].to_numpy()
y = tableau["classe"].to_numpy()
valeurs_alpha = [1e-6, 1e-4, 1e-3, 1e-2, 1e-1, 1.0]
effectif_apprentissage = 40
repetitions = 30
scores_apprentissage = np.empty((repetitions, len(valeurs_alpha)))
scores_validation = np.empty_like(scores_apprentissage)

for graine in range(repetitions):
    x_app, x_val, y_app, y_val = train_test_split(
        x, y, train_size=effectif_apprentissage,
        stratify=y, random_state=graine)
    # Même partition et même initialisation pour les six valeurs de alpha.
    for j, alpha in enumerate(valeurs_alpha):
        modele = creer_modele(alpha, graine, effectif_apprentissage)
        modele.fit(x_app, y_app)
        scores_apprentissage[graine, j] = modele.score(x_app, y_app)
        scores_validation[graine, j] = modele.score(x_val, y_val)

moyennes = scores_validation.mean(axis=0)
dispersions = scores_validation.std(axis=0, ddof=1)
differences = scores_validation - scores_validation[:, [0]]
print("alpha    app.   val.   ecart type   gain moyen   dispersion gain")
for j, alpha in enumerate(valeurs_alpha):
    print(f"{alpha:.0e}   {scores_apprentissage[:, j].mean():.3f}  "
          f"{moyennes[j]:.3f}     {dispersions[j]:.3f}       "
          f"{differences[:, j].mean():+.3f}          "
          f"{differences[:, j].std(ddof=1):.3f}")

# À égalité exacte, retenir la première valeur dans la liste fixée.
alpha_retenu = valeurs_alpha[int(np.argmax(moyennes))]
# En lot complet, la pénalité vaut alpha / (2 * effectif).
alpha_final = alpha_retenu * len(x) / effectif_apprentissage
modele_final = creer_modele(alpha_final, graine=0, effectif=len(x))
modele_final.fit(x, y)

# Tirage réservé à cette seule évaluation, après tous les choix.
x_test, y_test = make_moons(n_samples=80, noise=0.2, random_state=2026)
print(f"alpha retenu (40 observations) : {alpha_retenu:.0e}")
print(f"alpha final ({len(x)} observations) : {alpha_final:.0e}")
print(f"Exactitude développement : {modele_final.score(x, y):.3f}")
print(f"Exactitude test final    : {modele_final.score(x_test, y_test):.3f}")

# Moyennes et écarts types sur les trente partitions.
import matplotlib.pyplot as plt

# Conserver le format de la planche et prévoir une largeur imprimée de 89 mm.
largeur, hauteur = 453.2275, 291.985625  # points PDF
echelle = largeur / (89 * 72 / 25.4)
plt.rcParams.update({"pdf.fonttype": 42, "font.size": 8 * echelle})
fig, ax = plt.subplots(figsize=(largeur / 72, hauteur / 72))
fig.subplots_adjust(left=0.16, right=0.985, bottom=0.195, top=0.90)

abscisses = np.log10(valeurs_alpha)
ax.plot(abscisses, scores_apprentissage.mean(axis=0), "o-",
        color="black", markersize=6, linewidth=1.6,
        label="Apprentissage\u202f: moyenne")
ax.errorbar(abscisses, moyennes, yerr=dispersions, fmt="s--",
            color="0.25", markersize=6, linewidth=1.6, capsize=4,
            label="Validation\u202f: moyenne ± écart type")
ax.set_ylim(0.84, 1.008)
ax.set_yticks([0.86, 0.88, 0.90, 0.92, 0.94, 0.96, 0.98, 1.00])
ax.yaxis.set_major_formatter(lambda y, pos: f"{y:.2f}".replace(".", ","))
ax.set_xlabel(r"$\log_{10}(\alpha)$", fontsize=11.4 * echelle, labelpad=5)
ax.set_ylabel("Exactitude", fontsize=8.5 * echelle)
ax.set_title("Régularisation\u202f: trente partitions", fontsize=9 * echelle)
ax.legend(loc="lower left", frameon=False, handlelength=2,
          borderpad=0, borderaxespad=0.5, labelspacing=0.35)
fig.savefig("T2_DL_Sol_Ex5_alpha_validation.pdf",
            metadata={"Creator": None, "Producer": None, "CreationDate": None})
plt.show()
