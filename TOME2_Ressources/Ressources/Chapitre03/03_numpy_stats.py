import numpy as np

# Simulation d'une température en fonction du temps
temps = np.arange(0, 10, 0.5)  # de 0 à 9.5 par pas de 0.5

# Modèle simple : température qui augmente avec le temps,
# perturbée par un bruit gaussien
generateur = np.random.default_rng(seed=123)
temperature = 20.0 + 0.8 * temps + generateur.normal(
    loc=0.0, scale=0.5, size=temps.size
)

# Conversion en kelvins : opération vectorisée
temperature_k = temperature + 273.15

# Statistiques descriptives simples
moyenne = temperature.mean()
ecart_type = temperature.std(ddof=0)
minimum = temperature.min()
maximum = temperature.max()

print(f"Température moyenne = {moyenne:.2f} °C")
print(f"Écart type          = {ecart_type:.2f} °C")
print(f"Min, max            = {minimum:.2f} °C, {maximum:.2f} °C")
