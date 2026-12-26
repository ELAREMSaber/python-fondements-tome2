import math
import tkinter as tk
from tkinter import ttk, messagebox

CONVERSIONS = {
    "Longueur": {
        "Mètres vers pouces": lambda v: v / 0.0254,
        "Kilomètres vers milles terrestres": lambda v: v / 1.609344,
    },
    "Masse": {
        "Kilogrammes vers livres (lb)": lambda v: v / 0.45359237,
    },
    "Volume": {
        "Litres vers gallons (US)": lambda v: v / 3.785411784,
    },
    "Température": {
        "Celsius vers Fahrenheit": lambda v: v * (9 / 5) + 32,
    },
}

def mettre_a_jour_conversions(evenement=None):
    """Met à jour la liste des conversions selon la grandeur choisie."""
    grandeur = choix_grandeur.get()

    if grandeur in CONVERSIONS:
        noms_conversions = list(CONVERSIONS[grandeur].keys())
        choix_conversion.configure(values=noms_conversions)
        choix_conversion.set("")
        etiquette_resultat.config(text="Le résultat apparaîtra ici.")

def convertir():
    """Valide la saisie, applique la conversion et affiche le résultat."""
    grandeur = choix_grandeur.get()
    conversion = choix_conversion.get()
    valeur_texte = entree_valeur.get().strip()

    if not grandeur:
        messagebox.showwarning("Attention", "Veuillez choisir une grandeur.")
        return

    if not conversion:
        messagebox.showwarning("Attention",
            "Veuillez choisir une conversion.")
        return

    if not valeur_texte:
        messagebox.showwarning("Attention", "Veuillez saisir une valeur.")
        return

    try:
        valeur = float(valeur_texte.replace(",", "."))
        if not math.isfinite(valeur):
            raise ValueError("Nombre non fini.")
    except ValueError:
        messagebox.showerror("Erreur", "Saisissez un nombre réel fini.")
        return

    fonction_conversion = CONVERSIONS[grandeur][conversion]
    resultat = fonction_conversion(valeur)
    if not math.isfinite(resultat):
        messagebox.showerror("Erreur",
            "Résultat hors de la plage des flottants.")
        return

    etiquette_resultat.config(
        text=f"{conversion} : {valeur:g} -> {resultat:.6g}")

racine = tk.Tk()
racine.title("Convertisseur d'unités")

ttk.Label(racine, text="Grandeur :").pack(padx=10, pady=(12, 4))

choix_grandeur = ttk.Combobox(racine, state="readonly",
    values=list(CONVERSIONS.keys()))
choix_grandeur.pack(padx=10, pady=4)
choix_grandeur.bind("<<ComboboxSelected>>", mettre_a_jour_conversions)

ttk.Label(racine, text="Conversion :").pack(padx=10, pady=(12, 4))

choix_conversion = ttk.Combobox(racine, state="readonly", width=34)
choix_conversion.pack(padx=10, pady=4)

ttk.Label(racine, text="Valeur :").pack(padx=10, pady=(12, 4))

entree_valeur = ttk.Entry(racine, width=20)
entree_valeur.pack(padx=10, pady=4)

ttk.Button(racine, text="Convertir", command=convertir).pack(padx=10,
    pady=12)

etiquette_resultat = ttk.Label(racine, text="Le résultat apparaîtra ici.")
etiquette_resultat.pack(padx=10, pady=(4, 12))

racine.bind("<Return>", lambda evenement: convertir())

racine.mainloop()
