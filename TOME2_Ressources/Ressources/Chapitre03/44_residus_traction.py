import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

plt.rcParams["axes.prop_cycle"] = plt.cycler(color=["0.15", "0.50", "0.30"])
essai = pd.read_csv("traction_acier.csv")
x = essai["deformation"].to_numpy()
y = essai["contrainte_MPa"].to_numpy()
# Ajustement volontairement inadapté : une seule droite sur tout l'essai.
a, b = np.polyfit(x, y, deg=1)
residus = y - (a * x + b)
print(f"Pente globale = {a:.0f} MPa, "
      f"REQM = {np.sqrt(np.mean(residus**2)):.1f} MPa")
print(f"Coefficient de corrélation = {np.corrcoef(x, y)[0, 1]:.4f}")
fig, axes = plt.subplots(2, 1, figsize=(6.4, 5.6), sharex=True)
axes[0].plot(x, y, "o", markersize=3, label="Données synthétiques")
axes[0].plot(x, a * x + b, "-", label="Droite ajustée sur tout l'essai")
axes[0].set_ylabel("Contrainte (MPa)")
axes[0].legend()
axes[1].plot(x, residus, "o", markersize=3)
axes[1].axhline(0.0, linestyle="--", linewidth=1.0)
axes[1].set_xlabel("Déformation (sans dimension)")
axes[1].set_ylabel("Résidu (MPa)")
fig.tight_layout()
plt.show()
