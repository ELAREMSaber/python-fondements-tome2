import tkinter as tk
from tkinter import ttk, messagebox
from decimal import Decimal, DecimalException, ROUND_HALF_UP, localcontext

class ConvertisseurDevises:
    """Convertisseur de devises utilisant des taux fixes."""

    def __init__(self, racine):
        self.racine = racine
        self.racine.title("Convertisseur de devises")
        # Taux exprimés par rapport au dollar américain :
        # 1 USD = taux_par_usd[devise] unités de la devise considérée.
        self.taux_par_usd = {
            "USD": Decimal("1"), "EUR": Decimal("0.85"),
            "GBP": Decimal("0.75"), "JPY": Decimal("110")}
        devises = list(self.taux_par_usd.keys())
        ttk.Label(racine, text="Montant :").grid(row=0, column=0, padx=8,
            pady=8, sticky="e")
        self.entree_montant = ttk.Entry(racine, width=20)
        self.entree_montant.grid(row=0, column=1, padx=8, pady=8, sticky="w")
        ttk.Label(racine, text="De :").grid(row=1, column=0, padx=8, pady=8,
            sticky="e")
        self.devise_source = ttk.Combobox(racine, values=devises,
            state="readonly", width=10)
        self.devise_source.grid(row=1, column=1, padx=8, pady=8, sticky="w")
        ttk.Label(racine, text="Vers :").grid(row=2, column=0, padx=8,
            pady=8, sticky="e")
        self.devise_cible = ttk.Combobox(racine, values=devises,
            state="readonly", width=10)
        self.devise_cible.grid(row=2, column=1, padx=8, pady=8, sticky="w")
        bouton_convertir = ttk.Button(racine, text="Convertir",
            command=self.convertir)
        bouton_convertir.grid(row=3, column=0, padx=8, pady=10, sticky="e")
        bouton_inverser = ttk.Button(racine, text="Inverser",
            command=self.inverser)
        bouton_inverser.grid(row=3, column=1, padx=8, pady=10, sticky="w")
        self.resultat = tk.StringVar(master=racine,
            value="Le résultat apparaîtra ici.")
        ttk.Label(racine, textvariable=self.resultat).grid(row=4, column=0,
            columnspan=2, padx=8, pady=(4, 10))
        self.devise_source.set("USD")
        self.devise_cible.set("EUR")
        self.racine.bind("<Return>", lambda evenement: self.convertir())
        self.racine.grid_columnconfigure(0, weight=0)
        self.racine.grid_columnconfigure(1, weight=1)

    def inverser(self):
        """Échange la devise source et la devise cible."""
        source = self.devise_source.get()
        cible = self.devise_cible.get()

        self.devise_source.set(cible)
        self.devise_cible.set(source)

    def convertir(self):
        """Convertit le montant saisi et affiche le résultat arrondi."""
        montant_texte = self.entree_montant.get().strip()
        source = self.devise_source.get()
        cible = self.devise_cible.get()

        if not montant_texte:
            messagebox.showwarning("Attention",
                "Veuillez saisir un montant.")
            return

        if not source or not cible:
            messagebox.showwarning("Attention",
                "Veuillez sélectionner les deux devises.")
            return

        try:
            montant = Decimal(montant_texte.replace(",", "."))
        except DecimalException:
            messagebox.showerror("Conversion impossible",
                "Saisissez un montant numérique.", parent=self.racine)
            return
        if not montant.is_finite() or montant < 0:
            messagebox.showerror("Conversion impossible",
                "Le montant doit être fini et non négatif.",
                parent=self.racine)
            return
        montant = montant.copy_abs()  # Normalise aussi le zéro signé.
        if (source not in self.taux_par_usd
                or cible not in self.taux_par_usd):
            messagebox.showerror("Conversion impossible", "Devise inconnue.",
                parent=self.racine)
            return
        try:
            with localcontext() as contexte:
                contexte.prec = 28
                taux_source = self.taux_par_usd[source]
                taux_cible = self.taux_par_usd[cible]
                montant_converti = montant * taux_cible / taux_source
                montant_arrondi = montant_converti.quantize(Decimal("0.01"),
                    rounding=ROUND_HALF_UP)
        except DecimalException:
            messagebox.showerror("Conversion impossible",
                "Montant trop grand pour la précision choisie.",
                parent=self.racine)
            return

        self.resultat.set(f"{montant} {source} = {montant_arrondi} {cible}")

if __name__ == "__main__":
    racine = tk.Tk()
    application = ConvertisseurDevises(racine)
    racine.mainloop()
