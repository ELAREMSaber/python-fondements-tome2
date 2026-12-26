import tkinter as tk
from tkinter import ttk

racine = tk.Tk()

# Définir un style nommé sans modifier tous les boutons de l'application.
style = ttk.Style(racine)
style.configure("Accent.TButton", font=("Arial", 12, "bold"), padding=8)

# L'étiquette conserve le style du thème courant.
etiquette = ttk.Label(racine, text="Étiquette stylisée")
etiquette.grid(row=0, column=0, padx=10, pady=10)

bouton = ttk.Button(racine, text="Bouton stylisé", style="Accent.TButton")
bouton.grid(row=1, column=0, padx=10, pady=10)

racine.mainloop()
