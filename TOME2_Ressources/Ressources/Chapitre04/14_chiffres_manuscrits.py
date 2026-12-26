import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import accuracy_score, confusion_matrix

# -------------------------------------------------------------------
# (1) Chargement du jeu de données digits
# -------------------------------------------------------------------
digits = load_digits()

x = digits.data      # Chaque image 8x8 est aplatie en un vecteur de taille 64
y = digits.target    # Étiquette (chiffre 0, 1, ..., 9)

print("Forme de x :", x.shape)
print("Forme de y :", y.shape)

# -------------------------------------------------------------------
# (2) Affichage de quelques images représentatives
# -------------------------------------------------------------------
fig, axes = plt.subplots(2, 4, figsize=(6, 3))
axes = axes.ravel()

for i in range(8):
    axes[i].imshow(digits.images[i], cmap="gray", vmin=0, vmax=16)
    axes[i].set_title(f"Chiffre : {digits.target[i]}")
    axes[i].axis("off")

plt.suptitle("Exemples d'images du jeu digits")
plt.tight_layout()
plt.show()

# -------------------------------------------------------------------
# (3) Séparation apprentissage / test et normalisation simple
# -------------------------------------------------------------------
# Les intensités sont dans [0,16]. On les ramène dans [0,1] pour
# faciliter l'apprentissage du MLP.
x_normalise = x / 16.0

x_apprentissage, x_test, y_apprentissage, y_test = train_test_split(
    x_normalise,
    y,
    test_size=0.2,
    random_state=0,
    stratify=y,
)

print("Taille apprentissage :", x_apprentissage.shape[0])
print("Taille test          :", x_test.shape[0])

# -------------------------------------------------------------------
# (4) Entraînement d'un MLP pour la classification des chiffres
# -------------------------------------------------------------------
reseau = MLPClassifier(
    hidden_layer_sizes=(50,),  # une couche cachée de 50 neurones
    activation="relu",
    solver="adam",
    max_iter=500,
    random_state=0,
)

reseau.fit(x_apprentissage, y_apprentissage)

# Prédiction et exactitude sur l'ensemble de test
predictions = reseau.predict(x_test)
exactitude = accuracy_score(y_test, predictions)

print(f"Exactitude sur l'ensemble de test : {exactitude:.4f}")

# -------------------------------------------------------------------
# (5) Matrice de confusion et analyse des performances
# -------------------------------------------------------------------
matrice_confusion = confusion_matrix(y_test, predictions)

print("Matrice de confusion :")
print(matrice_confusion)

# Représentation vectorielle des effectifs de la matrice de confusion.
figure, axe = plt.subplots(figsize=(5.4, 5.0))
axe.pcolormesh(np.arange(11), np.arange(11), matrice_confusion,
               cmap="gray_r", vmin=0, vmax=matrice_confusion.max())
axe.invert_yaxis()
axe.set_aspect("equal")
axe.set_xticks(np.arange(10) + 0.5, labels=digits.target_names)
axe.set_yticks(np.arange(10) + 0.5, labels=digits.target_names)
for ligne in range(10):
    for colonne in range(10):
        effectif = matrice_confusion[ligne, colonne]
        teinte = "white" if effectif > matrice_confusion.max() / 2 else "black"
        axe.text(colonne + 0.5, ligne + 0.5, str(effectif),
                 ha="center", va="center", color=teinte, fontsize=10)
axe.set_xlabel("Classe prédite")
axe.set_ylabel("Classe réelle")
plt.title("Classification des chiffres : matrice de confusion")
plt.tight_layout()
plt.savefig("T2_DL_Sol_Ex6_confusion.pdf", bbox_inches="tight")
plt.show()
