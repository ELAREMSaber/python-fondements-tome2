import tkinter as tk
from tkinter import messagebox
from datetime import datetime
from pathlib import Path

class ApplicationJournal:
    """Journal local : chaque sauvegarde crée un fichier UTF-8."""

    def __init__(self, racine, dossier="entrees_journal"):
        self.racine = racine
        racine.title("Journal personnel")
        self.dossier = Path(dossier)
        self.dossier.mkdir(parents=True, exist_ok=True)
        self.contenu_reference = ""
        self.chemins_entrees = []
        self.texte = tk.Text(racine, width=40, height=14, wrap=tk.WORD)
        barre_texte = tk.Scrollbar(racine, command=self.texte.yview)
        self.texte.configure(yscrollcommand=barre_texte.set)
        self.texte.grid(row=0, column=0, sticky="nsew", padx=(10, 0),
            pady=10)
        barre_texte.grid(row=0, column=1, sticky="ns", pady=10)
        self.liste_entrees = tk.Listbox(racine, width=22, height=14,
            exportselection=False)
        barre_liste = tk.Scrollbar(racine, command=self.liste_entrees.yview)
        self.liste_entrees.configure(yscrollcommand=barre_liste.set)
        self.liste_entrees.grid(row=0, column=2, sticky="nsew", padx=(10, 0),
            pady=10)
        barre_liste.grid(row=0, column=3, sticky="ns", pady=10)
        self.liste_entrees.bind("<<ListboxSelect>>", self.charger_entree)
        tk.Button(racine, text="Sauvegarder une nouvelle entrée",
            command=self.sauvegarder_entree).grid(row=1, column=0,
            columnspan=4, pady=(0, 10))
        racine.grid_columnconfigure(0, weight=3)
        racine.grid_columnconfigure(2, weight=1)
        racine.grid_rowconfigure(0, weight=1)
        racine.protocol("WM_DELETE_WINDOW", self.fermer)
        self.charger_entrees()

    def lire_texte(self):
        """Lit le texte sans le saut de ligne final imposé par Tk."""
        return self.texte.get("1.0", "end-1c")

    def abandon_autorise(self):
        """Demande confirmation avant de perdre un brouillon modifié."""
        if self.lire_texte() == self.contenu_reference:
            return True
        return messagebox.askyesno("Brouillon non sauvegardé",
            "Abandonner les modifications en cours ?", parent=self.racine)

    def sauvegarder_entree(self):
        """Écrit une nouvelle entrée sans écraser un fichier déjà présent."""
        contenu = self.lire_texte()
        if not contenu.strip():
            messagebox.showwarning("Entrée vide", "Saisissez un texte.",
                parent=self.racine)
            return
        horodatage = datetime.now().strftime("%Y%m%d%H%M%S%f")
        chemin = self.dossier / f"entree_{horodatage}.txt"
        try:
            # Le mode x refuse toute collision de nom.
            with chemin.open("x", encoding="utf-8") as fichier:
                fichier.write(contenu)
        except (OSError, UnicodeError) as erreur:
            messagebox.showerror("Sauvegarde impossible", str(erreur),
                parent=self.racine)
            return  # Le brouillon reste visible en cas d'échec.
        self.texte.delete("1.0", tk.END)
        self.contenu_reference = ""
        self.charger_entrees()

    def charger_entrees(self):
        """Actualise la liste après une lecture réussie du répertoire."""
        try:
            fichiers = sorted(
                (p for p in self.dossier.iterdir()
                 if p.is_file() and p.name.startswith("entree_")
                 and p.suffix == ".txt"),
                key=lambda p: p.name, reverse=True)
        except OSError as erreur:
            messagebox.showerror("Répertoire inaccessible", str(erreur),
                parent=self.racine)
            return
        self.liste_entrees.delete(0, tk.END)
        self.chemins_entrees = fichiers
        for fichier in fichiers:
            try:
                date = datetime.strptime(fichier.stem[7:], "%Y%m%d%H%M%S%f")
                libelle = date.strftime("%d/%m/%Y %H:%M:%S")
            except ValueError:
                libelle = fichier.name
            self.liste_entrees.insert(tk.END, libelle)

    def charger_entree(self, evenement=None):
        """Charge une entrée sans détruire un brouillon sans confirmation."""
        selection = self.liste_entrees.curselection()
        if not selection:
            return
        fichier = self.chemins_entrees[selection[0]]
        try:
            contenu = fichier.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as erreur:
            messagebox.showerror("Lecture impossible", str(erreur),
                parent=self.racine)
            self.liste_entrees.selection_clear(0, tk.END)
            return
        if not self.abandon_autorise():
            self.liste_entrees.selection_clear(0, tk.END)
            return
        self.texte.delete("1.0", tk.END)
        self.texte.insert("1.0", contenu)
        self.contenu_reference = contenu

    def fermer(self):
        """Ne ferme la fenêtre qu'après traitement du brouillon éventuel."""
        if self.abandon_autorise():
            self.racine.destroy()

if __name__ == "__main__":
    racine = tk.Tk()
    try:
        application = ApplicationJournal(racine)
    except OSError as erreur:
        messagebox.showerror("Démarrage impossible", str(erreur),
            parent=racine)
        racine.destroy()
    else:
        racine.mainloop()
