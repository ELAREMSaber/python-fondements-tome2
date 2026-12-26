import tkinter as tk
from tkinter import ttk

CHAPITRES = {"Mathématiques": ["Suites", "Dérivation", "Probabilités"],
             "Physique": ["Mécanique", "Ondes", "Électricité"]}

def changer_matiere(evenement):
    """Remplit la liste avec les chapitres de la matière choisie."""
    liste.delete(0, tk.END)
    for chapitre in CHAPITRES[choix.get()]:
        liste.insert(tk.END, chapitre)
    etat.set("Choisissez un chapitre.")

def changer_chapitre(evenement):
    """Affiche le chapitre sélectionné, s'il y en a un."""
    selection = liste.curselection()
    if selection:
        etat.set(f"{choix.get()} : {liste.get(selection[0])}")

racine = tk.Tk()
racine.title("Choix d'un chapitre")
choix = ttk.Combobox(racine, values=list(CHAPITRES), state="readonly")
choix.pack(padx=10, pady=(10, 4))
choix.bind("<<ComboboxSelected>>", changer_matiere)
liste = tk.Listbox(racine, height=4, exportselection=False)
liste.pack(fill=tk.X, padx=10, pady=4)
liste.bind("<<ListboxSelect>>", changer_chapitre)
etat = tk.StringVar(master=racine, value="Choisissez une matière.")
ttk.Label(racine, textvariable=etat).pack(padx=10, pady=(4, 10))
racine.mainloop()
