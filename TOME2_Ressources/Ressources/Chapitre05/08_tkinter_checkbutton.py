import tkinter as tk
from tkinter import ttk

def afficher_selections():
    """Affiche l'état courant des options sélectionnées."""
    selections = []
    for option, var in options.items():
        if var.get():
            selections.append(option)
    print("Options sélectionnées :", ", ".join(selections))

racine = tk.Tk()
options = {"Option A": tk.BooleanVar(master=racine),
           "Option B": tk.BooleanVar(master=racine),
           "Option C": tk.BooleanVar(master=racine)}
for option, var in options.items():
    ttk.Checkbutton(racine, text=option, variable=var).pack(padx=10, pady=4)

tk.Button(racine, text="Afficher les sélections",
    command=afficher_selections).pack(padx=10, pady=4)
racine.mainloop()
