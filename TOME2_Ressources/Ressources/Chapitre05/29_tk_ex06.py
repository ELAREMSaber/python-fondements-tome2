import tkinter as tk
from tkinter import ttk, messagebox

class ApplicationTaches:
    """Application simple de gestion de tâches."""

    def __init__(self, racine):
        self.racine = racine
        self.racine.title("Application de liste de tâches")
        self.taches = []  # Libellé et état sont conservés séparément.
        self.entree_tache = ttk.Entry(racine, width=40)
        self.bouton_ajouter = ttk.Button(racine, text="Ajouter",
            command=self.ajouter_tache)
        self.liste_taches = tk.Listbox(racine, width=50, height=15,
            selectmode=tk.EXTENDED, exportselection=False)
        self.barre_defilement = ttk.Scrollbar(racine, orient=tk.VERTICAL,
            command=self.liste_taches.yview)
        self.liste_taches.configure(yscrollcommand=self.barre_defilement.set)
        cadre_actions = ttk.Frame(racine)
        cadre_actions.grid(row=2, column=0, columnspan=2, sticky="ew",
            padx=10, pady=8)
        self.bouton_basculer = ttk.Button(cadre_actions,
            text="Marquer comme terminée", command=self.basculer_etat)
        self.bouton_supprimer = ttk.Button(cadre_actions,
            text="Supprimer la sélection", command=self.supprimer_selection)
        self.bouton_effacer = ttk.Button(racine, text="Effacer tout",
            command=self.effacer_tout)
        self.entree_tache.grid(row=0, column=0, sticky="ew", padx=10,
            pady=10)
        self.bouton_ajouter.grid(row=0, column=1, padx=10, pady=10)
        self.liste_taches.grid(row=1, column=0, sticky="nsew", padx=(10, 0),
            pady=(0, 10))
        self.barre_defilement.grid(row=1, column=1, sticky="ns",
            pady=(0, 10))
        self.bouton_basculer.pack(side=tk.LEFT, padx=(0, 8))
        self.bouton_supprimer.pack(side=tk.RIGHT)
        self.bouton_effacer.grid(row=3, column=0, sticky="e", padx=10,
            pady=(0, 10))
        self.racine.grid_columnconfigure(0, weight=1)
        self.racine.grid_rowconfigure(1, weight=1)
        self.racine.bind("<Return>", lambda evenement: self.ajouter_tache())
        self.liste_taches.bind("<Double-Button-1>",
            self.basculer_par_double_clic)

    def actualiser_liste(self):
        """Reconstruit la liste à partir des libellés et des états."""
        self.liste_taches.delete(0, tk.END)
        for tache in self.taches:
            prefixe = "[x] " if tache["terminee"] else "[ ] "
            self.liste_taches.insert(tk.END, prefixe + tache["libelle"])

    def ajouter_tache(self):
        """Ajoute la tâche saisie lorsque le champ n'est pas vide."""
        tache = self.entree_tache.get().strip()

        if not tache:
            messagebox.showwarning("Attention", "Veuillez saisir une tâche.")
            return

        self.taches.append({"libelle": tache, "terminee": False})
        self.actualiser_liste()
        self.entree_tache.delete(0, tk.END)

    def basculer_etat(self):
        """Modifie l'état des tâches sélectionnées."""
        indices = self.liste_taches.curselection()

        if not indices:
            messagebox.showwarning("Attention",
                "Veuillez sélectionner au moins une tâche.")
            return

        for indice in indices:
            self.taches[indice]["terminee"] = (
                not self.taches[indice]["terminee"])
        self.actualiser_liste()
        for indice in indices:
            self.liste_taches.selection_set(indice)

    def basculer_par_double_clic(self, evenement):
        """Bascule la ligne pointée et ignore les zones vides."""
        indice = self.liste_taches.nearest(evenement.y)
        boite = self.liste_taches.bbox(indice)
        if (boite is not None
                and boite[1] <= evenement.y < boite[1] + boite[3]):
            self.liste_taches.selection_clear(0, tk.END)
            self.liste_taches.selection_set(indice)
            self.basculer_etat()
        # La liaison de classe ne doit plus modifier la sélection.
        return "break"

    def supprimer_selection(self):
        """Supprime les tâches sélectionnées."""
        indices = list(self.liste_taches.curselection())

        if not indices:
            messagebox.showwarning("Attention",
                "Veuillez sélectionner au moins une tâche à supprimer.")
            return

        # Supprimer du plus grand indice au plus petit évite les décalages.
        for indice in reversed(indices):
            del self.taches[indice]
        self.actualiser_liste()

    def effacer_tout(self):
        """Efface toutes les tâches après confirmation."""
        confirmation = messagebox.askyesno("Confirmation",
            "Voulez-vous vraiment effacer toutes les tâches ?")

        if confirmation:
            self.taches.clear()
            self.actualiser_liste()

if __name__ == "__main__":
    racine = tk.Tk()
    application = ApplicationTaches(racine)
    racine.mainloop()
