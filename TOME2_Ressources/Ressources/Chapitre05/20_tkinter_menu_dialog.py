import tkinter as tk
from tkinter import messagebox

# Fonction pour afficher une boîte "À propos"
def afficher_apropos():
    """Ouvre une boîte d'information rattachée à la fenêtre principale."""
    messagebox.showinfo("À propos", "Exemple de menus avec tkinter.",
        parent=racine)

racine = tk.Tk()

menu = tk.Menu(racine)
racine.config(menu=menu)

# Menu Fichier avec une option Quitter
menu_fichier = tk.Menu(menu, tearoff=0)
menu.add_cascade(label="Fichier", menu=menu_fichier)
menu_fichier.add_command(label="Quitter", command=racine.destroy)

# Menu Aide avec une boîte de dialogue "À propos"
menu_aide = tk.Menu(menu, tearoff=0)
menu.add_cascade(label="Aide", menu=menu_aide)
menu_aide.add_command(label="À propos", command=afficher_apropos)

tk.Label(racine, text="Utilisez les menus Fichier et Aide.").pack(padx=15,
    pady=20)

racine.mainloop()
