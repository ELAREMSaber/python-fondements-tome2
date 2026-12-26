"""Une seconde présentation utilisant le même calcul que main.py."""

from pathlib import Path
import sys
import tkinter as tk
from tkinter import ttk

from itineraires.calcul import chercher_itineraire
from itineraires.presentation import formater_itineraire
from itineraires.reseau import charger_reseau

CHEMIN_RESEAU = (Path(__file__).resolve().parent / "donnees" / "reseau.json")

class ApplicationItineraires(tk.Tk):
    """Conserve le réseau chargé et l'état courant des widgets."""
    def __init__(self, reseau):
        if not reseau:
            raise ValueError("Le réseau doit contenir au moins une station.")
        super().__init__()
        self.title("Calculateur d'itinéraires")
        self.resizable(False, False)
        self.reseau = reseau
        stations = list(reseau)
        self.depart = tk.StringVar(master=self,
            value="A" if "A" in reseau else stations[0])
        self.arrivee = tk.StringVar(master=self,
            value="F" if "F" in reseau else stations[0])
        self.texte_resultat = tk.StringVar(master=self,
            value="Choisissez les stations, puis cliquez sur Calculer.")

        cadre = ttk.Frame(self, padding=18)
        cadre.grid()
        ttk.Label(cadre, text="Départ").grid(
            row=0, column=0, sticky="w", pady=5)
        choix_depart = ttk.Combobox(cadre, textvariable=self.depart,
            values=stations, state="readonly", width=22)
        choix_depart.grid(row=0, column=1, padx=10, pady=5)
        choix_depart.bind("<<ComboboxSelected>>", self.invalider_resultat)
        ttk.Label(cadre, text="Arrivée").grid(
            row=1, column=0, sticky="w", pady=5)
        choix_arrivee = ttk.Combobox(cadre, textvariable=self.arrivee,
            values=stations, state="readonly", width=22)
        choix_arrivee.grid(row=1, column=1, padx=10, pady=5)
        choix_arrivee.bind("<<ComboboxSelected>>", self.invalider_resultat)
        ttk.Button(cadre, text="Calculer", command=self.calculer).grid(
            row=2, column=0, columnspan=2, pady=12)
        ttk.Label(cadre, textvariable=self.texte_resultat, justify="left",
            wraplength=460).grid(row=3, column=0, columnspan=2, sticky="w")

    def invalider_resultat(self, evenement=None):
        """Efface le résultat associé à d'anciennes stations."""
        self.texte_resultat.set("Sélection modifiée : cliquez sur Calculer.")

    def calculer(self):
        """Lit les choix, appelle le calcul et présente le résultat."""
        try:
            resultat = chercher_itineraire(self.reseau,
                self.depart.get(), self.arrivee.get())
        except ValueError as erreur:
            self.texte_resultat.set(f"Erreur : {erreur}")
        else:
            self.texte_resultat.set(formater_itineraire(resultat))

def main():
    """Charge le réseau, crée la fenêtre et lance les événements."""
    try:
        reseau = charger_reseau(CHEMIN_RESEAU)
    except FileNotFoundError:
        generateur = (Path(__file__).resolve().parent / "generer_donnees.py")
        print(f'Fichier absent : {CHEMIN_RESEAU}\n'
            f'Lancez : python "{generateur}"', file=sys.stderr)
        return 1
    except (ValueError, OSError) as erreur:
        print(f"Erreur : {erreur}", file=sys.stderr)
        return 1
    application = ApplicationItineraires(reseau)
    application.mainloop()
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
