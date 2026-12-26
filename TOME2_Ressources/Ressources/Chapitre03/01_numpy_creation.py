import numpy as np  # Calcul numérique sur tableaux

# Création à partir d'une liste Python
mesures = np.array([1.2, 1.5, 1.7, 1.6])

# Vecteur d'entiers de 0 à 9
entiers = np.arange(10)  # 0, 1, ..., 9

# 50 valeurs entre -1.0 et 1.0
x = np.linspace(-1.0, 1.0, 50)

# Matrice 3x3 de zéros
zeros = np.zeros((3, 3))

# Matrice 2x4 remplie de 1
uns = np.ones((2, 4))

# Matrice identité de taille 4
identite = np.eye(4)

# Forme des tableaux : nombre de valeurs sur chaque axe
print(mesures.shape)
print(zeros.shape)
