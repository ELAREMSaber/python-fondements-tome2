import numpy as np

# Système A x = b
matrice = np.array([[3.0, 1.0],
                    [1.0, 2.0]])
b = np.array([9.0, 8.0])

# Résolution du système
x = np.linalg.solve(matrice, b)

print("Solution x =", x)

# Vérification : A @ x doit être proche de b
residu = b - matrice @ x
print("Résidu b - A x =", residu)
