import numpy as np

x = np.linspace(0.0, 10.0, 11)  # 11 valeurs de 0 à 10

# Éléments individuels
premier = x[0]
dernier = x[-1]

# Découpages par tranches
milieu = x[3:8]      # éléments d'indices 3 à 7
un_sur_deux = x[::2] # un élément sur deux

# Tableau 3x4 pour illustrer l'indexation multidimensionnelle
m = np.arange(12).reshape((3, 4))

element = m[1, 2]   # ligne 1, colonne 2 (indices à partir de 0)
ligne = m[1, :]      # deuxième ligne complète
colonne = m[:, 2]    # troisième colonne complète

print("m =\n", m)
print("ligne =", ligne)
print("colonne =", colonne)

# Une vue partage les valeurs ; une copie numérique est indépendante.
copie = ligne.copy()
ligne[0] = -1
print("Après modification :", m[1, 0], copie[0])

# Le filtrage booléen extrait les valeurs qui satisfont la condition.
selection = x[x > 5]
print("Valeurs supérieures à 5 :", selection)
