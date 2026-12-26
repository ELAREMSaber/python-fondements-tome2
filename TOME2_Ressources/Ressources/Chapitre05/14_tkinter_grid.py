import tkinter as tk

racine = tk.Tk()
etiquette1 = tk.Label(racine, text="Ligne 0, Colonne 0")
etiquette2 = tk.Label(racine, text="Ligne 0, Colonne 1")
etiquette3 = tk.Label(racine, text="Ligne 1, Colonne 0")

etiquette1.grid(row=0, column=0, padx=8, pady=4)
etiquette2.grid(row=0, column=1, padx=8, pady=4)
etiquette3.grid(row=1, column=0, padx=8, pady=4)
racine.mainloop()
