from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import Perceptron
from sklearn.metrics import accuracy_score

# Génération et préparation des données (comme dans le script précédent)
x, y = make_moons(n_samples=500, noise=0.2, random_state=42)
x_apprentissage, x_test, y_apprentissage, y_test = train_test_split(
    x, y, test_size=0.2, random_state=42, shuffle=True, stratify=y
)

normalisation = StandardScaler()
normalisation.fit(x_apprentissage)
x_apprentissage_reduit = normalisation.transform(x_apprentissage)
x_test_reduit = normalisation.transform(x_test)

# Définition et entraînement du perceptron
classifieur = Perceptron(
    max_iter=1000,      # nombre maximal de passages sur l'apprentissage
    tol=1e-3,           # critère d'arrêt
    random_state=42,
)
classifieur.fit(x_apprentissage_reduit, y_apprentissage)

# Évaluation simple sur l'ensemble de test
predictions = classifieur.predict(x_test_reduit)
exactitude = accuracy_score(y_test, predictions)

print(f"Taux de bonne classification (perceptron) : {exactitude:.3f}")
