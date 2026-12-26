import numpy as np  # Bibliothèque de calcul numérique

# (1) Instants de 0 à 10 s par pas de 0.5 s
t = np.arange(0.0, 10.0 + 0.5, 0.5)
# Remarque : la deuxième valeur est la borne d'arrêt exclue.
# On ajoute 0.5 pour inclure 10.0 dans le tableau.

# (2) Température en degrés Celsius : modèle affine + bruit gaussien
#     Température initiale + pente * temps + bruit
temperature_initiale_c = 20.0   # température initiale en degrés Celsius
a = 0.8     # pente en degrés Celsius par seconde

# Graine fixée pour reproduire le même tirage dans cet environnement
generateur = np.random.default_rng(seed=123)

# Bruit gaussien de moyenne 0 et d'écart type 0.5 degré
bruit = generateur.normal(loc=0.0, scale=0.5, size=t.size)

temperature_c = temperature_initiale_c + a * t + bruit

# (3) Statistiques descriptives des températures
temperature_moyenne = temperature_c.mean()
ecart_type = temperature_c.std(ddof=0)
temperature_minimale = temperature_c.min()
temperature_maximale = temperature_c.max()

print(f"Température moyenne   = {temperature_moyenne:.2f} °C")
print(f"Écart type            = {ecart_type:.2f} °C")
print(
    f"Minimum, maximum      = {temperature_minimale:.2f} °C, "
    f"{temperature_maximale:.2f} °C"
)

# (4) Conversion vectorisée en kelvins
#     Ajouter 273.15 à chaque température en degrés Celsius
temperature_k = temperature_c + 273.15

print("Premières valeurs en °C :", temperature_c[:5])
print("Premières valeurs en K  :", temperature_k[:5])
