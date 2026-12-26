import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
import re

class GestionnaireTachesLyceens:
    """Application de gestion de tâches scolaires pour lycéens."""

    def __init__(self, racine):
        self.racine = racine
        self.racine.title("Gestionnaire de tâches pour lycéens")
        self.descriptions = {}
        ttk.Label(racine, text="Nom de la tâche :").grid(row=0, column=0,
            sticky="e", padx=6, pady=6)
        self.var_nom = tk.StringVar(master=racine)
        ttk.Entry(racine, textvariable=self.var_nom, width=32).grid(row=0,
            column=1, sticky="we", padx=6, pady=6)
        ttk.Label(racine, text="Date d'échéance (JJ/MM/AAAA) :").grid(row=1,
            column=0, sticky="e", padx=6, pady=6)
        self.var_date = tk.StringVar(master=racine)
        ttk.Entry(racine, textvariable=self.var_date, width=16).grid(row=1,
            column=1, sticky="w", padx=6, pady=6)
        ttk.Label(racine, text="Matière :").grid(row=2, column=0, sticky="e",
            padx=6, pady=6)
        self.var_matiere = tk.StringVar(master=racine)
        self.choix_matiere = ttk.Combobox(racine,
            textvariable=self.var_matiere, values=["Mathématiques",
            "Sciences", "Histoire", "Langues", "Éducation physique"],
            state="readonly", width=22)
        self.choix_matiere.grid(row=2, column=1, sticky="w", padx=6, pady=6)
        ttk.Label(racine, text="Description :").grid(row=3, column=0,
            sticky="ne", padx=6, pady=6)
        self.texte_description = tk.Text(racine, width=40, height=4,
            wrap=tk.WORD)
        self.texte_description.grid(row=3, column=1, sticky="we", padx=6,
            pady=6)
        cadre_boutons = ttk.Frame(racine)
        cadre_boutons.grid(row=4, column=0, columnspan=2, sticky="we",
            padx=6, pady=6)
        ttk.Button(cadre_boutons, text="Ajouter une tâche",
            command=self.ajouter_tache).pack(side=tk.LEFT, padx=4)
        ttk.Button(cadre_boutons, text="Mettre à jour",
            command=self.mettre_a_jour_tache).pack(side=tk.LEFT, padx=4)
        ttk.Button(cadre_boutons, text="Retirer une tâche",
            command=self.retirer_tache).pack(side=tk.LEFT, padx=4)
        self.tableau = ttk.Treeview(racine,
            columns=("nom", "date", "matiere"), show="headings",
            selectmode="browse")
        self.tableau.heading("nom", text="Nom de la tâche")
        self.tableau.heading("date", text="Date")
        self.tableau.heading("matiere", text="Matière")
        self.tableau.column("nom", width=220, anchor="w")
        self.tableau.column("date", width=110, anchor="center")
        self.tableau.column("matiere", width=150, anchor="center")
        self.tableau.grid(row=5, column=0, columnspan=2, sticky="nsew",
            padx=6, pady=(0, 6))
        barre_tableau = ttk.Scrollbar(racine, orient=tk.VERTICAL,
            command=self.tableau.yview)
        self.tableau.configure(yscrollcommand=barre_tableau.set)
        barre_tableau.grid(row=5, column=2, sticky="ns", pady=(0, 6))
        self.racine.grid_columnconfigure(1, weight=1)
        self.racine.grid_rowconfigure(5, weight=1)
        self.tableau.bind("<<TreeviewSelect>>", self.charger_dans_formulaire)

    @staticmethod
    def date_valide(date_texte):
        """Vérifie le format JJ/MM/AAAA et la validité de la date."""
        if not re.fullmatch(r"[0-9]{2}/[0-9]{2}/[0-9]{4}", date_texte):
            return False

        try:
            datetime.strptime(date_texte, "%d/%m/%Y")
        except ValueError:
            return False

        return True

    def champs_valides(self):
        """Vérifie les champs obligatoires du formulaire."""
        nom = self.var_nom.get().strip()
        date = self.var_date.get().strip()
        matiere = self.var_matiere.get().strip()

        if not nom:
            messagebox.showerror("Erreur",
                "Veuillez saisir le nom de la tâche.")
            return False

        if not date:
            messagebox.showerror("Erreur",
                "Veuillez saisir la date d'échéance.")
            return False

        if not self.date_valide(date):
            messagebox.showerror("Erreur",
                "Saisissez une date existante au format JJ/MM/AAAA.")
            return False

        if not matiere:
            messagebox.showerror("Erreur", "Veuillez choisir une matière.")
            return False

        return True

    def lire_formulaire(self):
        """Renvoie les valeurs courantes du formulaire."""
        nom = self.var_nom.get().strip()
        date = self.var_date.get().strip()
        matiere = self.var_matiere.get().strip()
        description = self.texte_description.get("1.0", "end-1c")

        return nom, date, matiere, description

    def vider_formulaire(self):
        """Réinitialise les champs du formulaire."""
        self.var_nom.set("")
        self.var_date.set("")
        self.var_matiere.set("")
        self.texte_description.delete("1.0", tk.END)

    def ajouter_tache(self):
        """Ajoute une tâche dans le tableau."""
        if not self.champs_valides():
            return

        nom, date, matiere, description = self.lire_formulaire()

        identifiant = self.tableau.insert("", tk.END,
            values=(nom, date, matiere))
        self.descriptions[identifiant] = description

        # Le formulaire vide ne doit plus désigner une ancienne tâche.
        self.tableau.selection_remove(self.tableau.selection())
        self.vider_formulaire()

    def charger_dans_formulaire(self, evenement=None):
        """Recharge le formulaire à partir de la tâche sélectionnée."""
        selection = self.tableau.selection()

        if not selection:
            return

        identifiant = selection[0]
        nom, date, matiere = self.tableau.item(identifiant, "values")
        description = self.descriptions.get(identifiant, "")

        self.var_nom.set(nom)
        self.var_date.set(date)
        self.var_matiere.set(matiere)

        self.texte_description.delete("1.0", tk.END)
        self.texte_description.insert(tk.END, description)

    def mettre_a_jour_tache(self):
        """Met à jour la tâche sélectionnée."""
        selection = self.tableau.selection()

        if not selection:
            messagebox.showwarning("Attention",
                "Veuillez sélectionner une tâche à mettre à jour.")
            return

        if not self.champs_valides():
            return

        identifiant = selection[0]
        nom, date, matiere, description = self.lire_formulaire()

        self.tableau.item(identifiant, values=(nom, date, matiere))
        self.descriptions[identifiant] = description

        messagebox.showinfo("Information", "Tâche mise à jour.")

    def retirer_tache(self):
        """Retire la tâche sélectionnée après confirmation."""
        selection = self.tableau.selection()

        if not selection:
            messagebox.showwarning("Attention",
                "Veuillez sélectionner une tâche à retirer.")
            return

        confirmation = messagebox.askyesno("Confirmation",
            "Voulez-vous retirer la tâche sélectionnée ?")

        if confirmation:
            identifiant = selection[0]
            self.tableau.delete(identifiant)
            self.descriptions.pop(identifiant, None)
            self.vider_formulaire()

if __name__ == "__main__":
    racine = tk.Tk()
    application = GestionnaireTachesLyceens(racine)
    racine.mainloop()
