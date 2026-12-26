import tkinter as tk
from tkinter import messagebox, simpledialog
from datetime import datetime
import re

class CalendrierEvenementsScolaires:
    """Calendrier simple d'événements scolaires."""

    def __init__(self, racine):
        self.racine = racine
        self.racine.title("Calendrier des événements scolaires")
        self.evenements = {}
        self.date_affichee = None  # Date de la liste visible.
        tk.Label(racine, text="Date (JJ/MM/AAAA) :").grid(row=0, column=0,
            sticky="e", padx=8, pady=8)
        self.var_date = tk.StringVar(master=racine)
        self.entree_date = tk.Entry(racine, textvariable=self.var_date,
            width=14)
        self.entree_date.grid(row=0, column=1, sticky="w", padx=8, pady=8)
        self.entree_date.bind("<Return>",
            lambda evenement: self.afficher_evenements())
        self.liste_evenements = tk.Listbox(racine, height=10, width=48,
            exportselection=False)
        self.liste_evenements.grid(row=1, column=0, columnspan=2,
            sticky="nsew", padx=(8, 0), pady=(0, 8))
        barre_defilement = tk.Scrollbar(racine, orient=tk.VERTICAL,
            command=self.liste_evenements.yview)
        barre_defilement.grid(row=1, column=2, sticky="ns", pady=(0, 8),
            padx=(0, 8))
        self.liste_evenements.configure(yscrollcommand=barre_defilement.set)
        cadre_boutons = tk.Frame(racine)
        cadre_boutons.grid(row=2, column=0, columnspan=3, sticky="we",
            padx=8, pady=4)
        tk.Button(cadre_boutons, text="Afficher",
            command=self.afficher_evenements).pack(side=tk.LEFT, padx=4)
        tk.Button(cadre_boutons, text="Ajouter",
            command=self.ajouter_evenement).pack(side=tk.LEFT, padx=4)
        tk.Button(cadre_boutons, text="Supprimer",
            command=self.supprimer_evenement).pack(side=tk.LEFT, padx=4)
        self.message_etat = tk.StringVar(master=racine, value="Prêt.")
        barre_etat = tk.Label(racine, textvariable=self.message_etat, bd=1,
            relief=tk.SUNKEN, anchor="w")
        barre_etat.grid(row=3, column=0, columnspan=3, sticky="we", padx=0,
            pady=(4, 0))
        racine.grid_columnconfigure(1, weight=1)
        racine.grid_rowconfigure(1, weight=1)

    @staticmethod
    def date_valide(date_texte):
        """Vérifie que la date respecte le format JJ/MM/AAAA."""
        if not re.fullmatch(r"[0-9]{2}/[0-9]{2}/[0-9]{4}", date_texte):
            return False
        try:
            datetime.strptime(date_texte, "%d/%m/%Y")
        except ValueError:
            return False

        return True

    def definir_message(self, texte):
        """Met à jour la barre d'état."""
        self.message_etat.set(texte)

    def lire_date_valide(self):
        """Lit la date saisie et vérifie sa validité."""
        date = self.var_date.get().strip()

        if not date:
            messagebox.showerror("Erreur",
                "Veuillez saisir une date au format JJ/MM/AAAA.")
            self.definir_message("Date manquante.")
            return None

        if not self.date_valide(date):
            messagebox.showerror("Erreur",
                "Saisissez une date existante au format JJ/MM/AAAA.")
            self.definir_message("Date invalide.")
            return None

        return date

    def rafraichir_liste(self, date):
        """Affiche les événements associés à la date donnée."""
        self.date_affichee = date
        self.liste_evenements.delete(0, tk.END)

        for evenement in self.evenements.get(date, []):
            self.liste_evenements.insert(tk.END, evenement)

    def supprimer_date_si_vide(self, date):
        """Supprime une date du dictionnaire si elle n'a plus d'événement."""
        if date in self.evenements and not self.evenements[date]:
            del self.evenements[date]

    def afficher_evenements(self):
        """Affiche les événements associés à la date saisie."""
        date = self.lire_date_valide()

        if date is None:
            return

        self.rafraichir_liste(date)

        if date in self.evenements and self.evenements[date]:
            self.definir_message(f"Événements affichés pour le {date}.")
        else:
            self.definir_message(f"Aucun événement pour le {date}.")

    def ajouter_evenement(self):
        """Ajoute un événement à la date saisie."""
        date = self.lire_date_valide()

        if date is None:
            return

        texte = simpledialog.askstring("Ajouter un événement",
            "Description de l'événement :", parent=self.racine)

        if texte is None:
            self.definir_message("Ajout annulé.")
            return

        texte = texte.strip()

        if not texte:
            messagebox.showwarning("Attention",
                "La description de l'événement est vide.")
            self.definir_message("Événement vide, non ajouté.")
            return

        self.evenements.setdefault(date, []).append(texte)
        self.rafraichir_liste(date)
        self.definir_message(f"Événement ajouté pour le {date}.")

    def supprimer_evenement(self):
        """Supprime l'événement sélectionné pour la date saisie."""
        date = self.lire_date_valide()

        if date is None:
            return

        if date != self.date_affichee:
            messagebox.showwarning("Date modifiée",
                "Affichez les événements de cette date "
                "avant de les supprimer.", parent=self.racine)
            return

        if date not in self.evenements or not self.evenements[date]:
            self.definir_message(
                f"Aucun événement à supprimer pour le {date}.")
            return

        selection = self.liste_evenements.curselection()

        if not selection:
            messagebox.showwarning("Attention",
                "Veuillez sélectionner un événement à supprimer.")
            self.definir_message(
                "Suppression impossible : aucune sélection.")
            return

        confirmation = messagebox.askyesno("Confirmation",
            "Voulez-vous supprimer l'événement sélectionné ?")

        if not confirmation:
            self.definir_message("Suppression annulée.")
            return

        indice = selection[0]
        del self.evenements[date][indice]

        self.supprimer_date_si_vide(date)
        self.rafraichir_liste(date)

        self.definir_message(f"Événement supprimé pour le {date}.")

if __name__ == "__main__":
    racine = tk.Tk()
    application = CalendrierEvenementsScolaires(racine)
    racine.mainloop()
