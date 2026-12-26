"""Découper un calcul pour rendre régulièrement la main à Tk.

Lancer : python calcul_par_lots.py
Le calcul porte sur les carrés des entiers de 0 à 99 999.
"""

import tkinter as tk
from tkinter import ttk

NOMBRE = 100_000
TAILLE_LOT = 1000


class CalculParLots:
    """Conserve l'état du calcul et un seul rappel programmé."""

    def __init__(self, racine):
        self.racine = racine
        self.indice = 0
        self.somme = 0
        self.rappel = None
        racine.title("Calcul par lots")
        self.etat = ttk.Label(racine, text="Calcul en attente", padding=15)
        self.etat.pack()
        racine.protocol("WM_DELETE_WINDOW", self.fermer)
        self.rappel = racine.after(1, self.traiter_lot)

    def traiter_lot(self):
        """Traite au plus mille entiers, puis programme la suite."""
        self.rappel = None
        fin = min(self.indice + TAILLE_LOT, NOMBRE)
        self.somme += sum(k * k for k in range(self.indice, fin))
        self.indice = fin
        if fin < NOMBRE:
            self.etat.config(text=f"Progression : {fin}/{NOMBRE}")
            self.rappel = self.racine.after(1, self.traiter_lot)
        else:
            self.etat.config(text=f"Somme des carrés : {self.somme}")

    def fermer(self):
        """Annule le rappel avant de fermer la fenêtre."""
        if self.rappel is not None:
            self.racine.after_cancel(self.rappel)
            self.rappel = None
        self.racine.destroy()


if __name__ == "__main__":
    fenetre = tk.Tk()
    application = CalculParLots(fenetre)
    fenetre.mainloop()
