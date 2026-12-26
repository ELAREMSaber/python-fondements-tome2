from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import accuracy_score

# Génération et préparation des données
x, y = make_moons(n_samples=500, noise=0.2, random_state=42)
x_apprentissage, x_test, y_apprentissage, y_test = train_test_split(
    x, y, test_size=0.2, random_state=42, shuffle=True, stratify=y
)

normalisation = StandardScaler()
normalisation.fit(x_apprentissage)
x_apprentissage_reduit = normalisation.transform(x_apprentissage)
x_test_reduit = normalisation.transform(x_test)

# Définition d'un MLP avec deux couches cachées
reseau = MLPClassifier(
    hidden_layer_sizes=(20, 20),  # deux couches de 20 neurones chacune
    activation="relu",            # fonction d'activation ReLU
    solver="adam",                # optimisation adaptative des poids du réseau
    max_iter=2000,                # nombre maximal d'époques
    random_state=42,
)

reseau.fit(x_apprentissage_reduit, y_apprentissage)

# Évaluation sur l'ensemble de test
predictions = reseau.predict(x_test_reduit)
exactitude = accuracy_score(y_test, predictions)

print(f"Taux de bonne classification (MLP) : {exactitude:.3f}")
