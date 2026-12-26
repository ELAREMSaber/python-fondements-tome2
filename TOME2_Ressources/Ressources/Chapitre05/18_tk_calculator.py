import tkinter as tk
from tkinter import messagebox

from calculatrice_logique import Calculatrice, ErreurCalcul

class ApplicationCalculatrice:
    """Relie les composants Tk à un objet Calculatrice."""

    def __init__(self, racine):
        self.racine = racine
        racine.title("Calculatrice simple")
        self.calculatrice = Calculatrice()
        self.var_affichage = tk.StringVar(master=racine)
        self.var_attente = tk.StringVar(master=racine)
        tk.Label(racine, textvariable=self.var_attente, anchor="e").grid(
            row=0, column=0, columnspan=4, sticky="ew", padx=5)
        tk.Entry(racine, textvariable=self.var_affichage, justify="right",
            font=("Arial", 14), width=20).grid(row=1, column=0,
            columnspan=4, sticky="nsew", padx=5, pady=5)
        for ligne, touches in enumerate(["789/", "456*", "123-", "0.+="],
                                        start=2):
            for colonne, texte in enumerate(touches):
                tk.Button(racine, text=texte, font=("Arial", 12),
                    command=self.commande(texte)).grid(row=ligne,
                    column=colonne, sticky="nsew", padx=2, pady=2)
        tk.Button(racine, text="Effacer", command=self.commande("C")).grid(
            row=6, column=0, columnspan=4, sticky="nsew", padx=2, pady=2)
        for indice in range(2, 7):
            racine.grid_rowconfigure(indice, weight=1)
        for indice in range(4):
            racine.grid_columnconfigure(indice, weight=1)
        racine.bind("<Return>", lambda evenement: self.commande("=")())

    def commande(self, texte):
        """Construit la fonction de rappel associée à une touche."""
        calcul = self.calculatrice
        if texte == "=":
            return lambda: self.executer(calcul.calculer)
        if texte == "C":
            return lambda: self.executer(calcul.effacer)
        if texte in "+-*/":
            return lambda: self.executer(calcul.choisir_operation, texte)
        return lambda: self.executer(calcul.ajouter_caractere, texte)

    def executer(self, action, *arguments):
        """Transmet l'affichage à la logique, agit, puis actualise."""
        self.calculatrice.saisie = self.var_affichage.get()  # saisie clavier
        try:
            action(*arguments)
        except ErreurCalcul as erreur:
            messagebox.showerror("Calcul impossible", str(erreur),
                parent=self.racine)
        self.var_affichage.set(self.calculatrice.saisie)
        self.var_attente.set(self.calculatrice.description())

if __name__ == "__main__":
    racine = tk.Tk()
    ApplicationCalculatrice(racine)
    racine.mainloop()
