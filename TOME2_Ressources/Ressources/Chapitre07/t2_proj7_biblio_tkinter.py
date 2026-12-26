import csv
import pathlib
import tempfile
import shutil
import tkinter as tk
from tkinter import ttk, messagebox
CHEMIN_FICHIER = "biblio_scientifique.csv"
COLONNES = ["titre", "auteurs", "annee", "mots_cles", "type_doc"]

def initialiser_fichier_biblio(path: str) -> None:
    """Crée le fichier CSV avec en-tête si celui-ci n'existe pas encore."""
    fpath = pathlib.Path(path)
    try:
        with fpath.open("x", newline="", encoding="utf-8") as f:
            csv.writer(f).writerow(COLONNES)
    except FileExistsError:
        pass

def verifier_reference(reference: dict) -> None:
    """Vérifie le schéma d'une référence avant lecture ou sauvegarde."""
    if set(reference) != set(COLONNES):
        raise ValueError(
            "Une référence doit contenir les cinq champs prévus.")
    if any(not isinstance(v, str) for v in reference.values()):
        raise ValueError("Chaque champ doit être une chaîne de caractères.")
    if not reference["titre"].strip():
        raise ValueError("Le titre d'une référence ne peut pas être vide.")

def charger_bibliotheque(path: str) -> list[dict]:
    """Charge les références depuis le fichier CSV sous la forme d'une
    liste de dictionnaires."""
    initialiser_fichier_biblio(path)
    references: list[dict] = []
    with open(path, "r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f, strict=True)
        if (reader.fieldnames is None
            or set(reader.fieldnames) != set(COLONNES)
            or len(reader.fieldnames) != len(COLONNES)):
            raise ValueError(
                "En-tête CSV invalide : cinq colonnes attendues.")
        for row in reader:
            if None in row or any(v is None for v in row.values()):
                raise ValueError("Ligne CSV incomplète ou trop longue.")
            verifier_reference(row)
            references.append(row)
    return references

def sauvegarder_bibliotheque(path: str, references: list[dict]) -> None:
    """Remplace le fichier seulement après une écriture temporaire
    réussie."""
    for reference in references:
        verifier_reference(reference)
    destination = pathlib.Path(path)
    temporaire = None
    try:
        with tempfile.NamedTemporaryFile(mode="w", newline="",
            encoding="utf-8", delete=False, dir=destination.parent,
            prefix=destination.name + ".", suffix=".tmp") as fichier:
            temporaire = pathlib.Path(fichier.name)
            writer = csv.DictWriter(fichier, fieldnames=COLONNES)
            writer.writeheader()
            writer.writerows(references)
        if destination.exists():
            shutil.copymode(destination, temporaire)
        temporaire.replace(destination)
    finally:
        if temporaire is not None:
            temporaire.unlink(missing_ok=True)

class ApplicationBibliotheque(tk.Frame):
    """Interface graphique principale pour la gestion de la bibliothèque."""

    def __init__(self, master: tk.Tk, chemin_csv: str = CHEMIN_FICHIER):
        if master is None:
            raise ValueError("Une fenêtre racine Tk explicite est requise.")
        super().__init__(master)
        self.pack(fill="both", expand=True)
        self.master.title("Gestionnaire de bibliothèque scientifique")
        self.chemin_csv = chemin_csv
        # Données en mémoire : liste de dictionnaires
        self.references: list[dict] = charger_bibliotheque(self.chemin_csv)
        # Construction de l'interface
        self._creer_widgets()
        self._rafraichir_tableau(self.references)
    # Construction de l'interface
    def _creer_widgets(self) -> None:
        """Assemble formulaire, filtre, tableau et commande de fermeture."""
        self._creer_saisie()
        self._creer_filtre()
        self._creer_tableau()
        # Bouton de fermeture
        cadre_quit = tk.Frame(self)
        cadre_quit.pack(fill="x", padx=8, pady=4)
        tk.Button(cadre_quit, text="Quitter",
            command=self.master.destroy).pack(side="right")

    def _creer_saisie(self) -> None:
        """Construit les champs et leurs variables de contrôle."""
        # Cadre principal pour la saisie
        cadre_saisie = tk.LabelFrame(self, text="Nouvelle référence")
        cadre_saisie.pack(fill="x", padx=8, pady=6)
        # Champs de saisie
        self.var_titre = tk.StringVar(master=self)
        self.var_auteurs = tk.StringVar(master=self)
        self.var_annee = tk.StringVar(master=self)
        self.var_mots_cles = tk.StringVar(master=self)
        self.var_type_doc = tk.StringVar(master=self)
        # Ligne 1 : titre
        tk.Label(cadre_saisie, text="Titre :").grid(row=0, column=0,
            sticky="e", padx=4, pady=2)
        tk.Entry(cadre_saisie, textvariable=self.var_titre,
            width=50).grid(row=0, column=1, columnspan=3, sticky="we",
            padx=4, pady=2)
        # Ligne 2 : auteurs
        tk.Label(cadre_saisie, text="Auteurs :").grid(row=1, column=0,
            sticky="e", padx=4, pady=2)
        tk.Entry(cadre_saisie, textvariable=self.var_auteurs,
            width=50).grid(row=1, column=1, columnspan=3, sticky="we",
            padx=4, pady=2)
        # Ligne 3 : année, type
        tk.Label(cadre_saisie, text="Année :").grid(row=2, column=0,
            sticky="e", padx=4, pady=2)
        tk.Entry(cadre_saisie, textvariable=self.var_annee,
            width=10).grid(row=2, column=1, sticky="w", padx=4, pady=2)
        tk.Label(cadre_saisie, text="Type :").grid(row=2, column=2,
            sticky="e", padx=4, pady=2)
        tk.Entry(cadre_saisie, textvariable=self.var_type_doc,
            width=15).grid(row=2, column=3, sticky="w", padx=4, pady=2)
        # Ligne 4 : mots-clés
        tk.Label(cadre_saisie, text="Mots clés :").grid(row=3, column=0,
            sticky="e", padx=4, pady=2)
        tk.Entry(cadre_saisie, textvariable=self.var_mots_cles,
            width=50).grid(row=3, column=1, columnspan=3, sticky="we",
            padx=4, pady=2)
        self._creer_actions_saisie(cadre_saisie)

    def _creer_actions_saisie(self, cadre_saisie) -> None:
        """Relie les boutons aux opérations sur les références."""
        # Boutons d'action pour la saisie
        cadre_boutons_saisie = tk.Frame(cadre_saisie)
        cadre_boutons_saisie.grid(row=4, column=0, columnspan=4, pady=4)
        tk.Button(cadre_boutons_saisie, text="Ajouter",
            command=self.ajouter_reference).pack(side="left", padx=4)
        tk.Button(cadre_boutons_saisie, text="Effacer",
            command=self.effacer_champs).pack(side="left", padx=4)
        tk.Button(cadre_boutons_saisie, text="Sauvegarder",
            command=self.sauvegarder).pack(side="left", padx=4)

    def _creer_filtre(self) -> None:
        """Construit le champ de recherche et ses deux commandes."""
        # Cadre pour la recherche
        cadre_filtre = tk.LabelFrame(self, text="Filtrage des références")
        cadre_filtre.pack(fill="x", padx=8, pady=6)
        self.var_filtre = tk.StringVar(master=self)
        tk.Label(cadre_filtre,
            text="Filtre (titre, auteurs ou mots-clés) :").grid(row=0,
            column=0, sticky="e", padx=4, pady=2)
        tk.Entry(cadre_filtre, textvariable=self.var_filtre,
            width=30).grid(row=0, column=1, sticky="we", padx=4, pady=2)
        tk.Button(cadre_filtre, text="Appliquer filtre",
            command=self.appliquer_filtre).grid(row=0, column=2, padx=4,
            pady=2)
        tk.Button(cadre_filtre, text="Réinitialiser",
            command=self.reinitialiser_filtre).grid(row=0, column=3, padx=4,
            pady=2)

    def _creer_tableau(self) -> None:
        """Construit les colonnes et la barre de défilement."""
        # Cadre pour le tableau des références
        cadre_tableau = tk.LabelFrame(self, text="Références enregistrées")
        cadre_tableau.pack(fill="both", expand=True, padx=8, pady=6)
        colonnes = ("titre", "auteurs", "annee", "mots_cles", "type_doc")
        self.tree = ttk.Treeview(cadre_tableau, columns=colonnes,
            show="headings", height=10)
        # En-têtes de colonnes
        self.tree.heading("titre", text="Titre")
        self.tree.heading("auteurs", text="Auteurs")
        self.tree.heading("annee", text="Année")
        self.tree.heading("mots_cles", text="Mots clés")
        self.tree.heading("type_doc", text="Type")
        # Largeurs approximatives
        self.tree.column("titre", width=250)
        self.tree.column("auteurs", width=180)
        self.tree.column("annee", width=60, anchor="center")
        self.tree.column("mots_cles", width=180)
        self.tree.column("type_doc", width=100)
        # Barre de défilement verticale
        scrollbar = ttk.Scrollbar(cadre_tableau, orient="vertical",
            command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
    # Opérations sur la bibliothèque
    def _rafraichir_tableau(self, liste_refs: list[dict]) -> None:
        """(Re)peuple le tableau à partir d'une liste de références."""
        # Nettoyage du tableau
        for item in self.tree.get_children():
            self.tree.delete(item)
        # Insertion des lignes
        for ref in liste_refs:
            self.tree.insert("", "end",
                values=(ref.get("titre", ""), ref.get("auteurs", ""),
                ref.get("annee", ""), ref.get("mots_cles", ""),
                ref.get("type_doc", "")))

    def effacer_champs(self) -> None:
        """Efface le contenu des champs de saisie."""
        self.var_titre.set("")
        self.var_auteurs.set("")
        self.var_annee.set("")
        self.var_mots_cles.set("")
        self.var_type_doc.set("")

    def ajouter_reference(self) -> None:
        """Ajoute une nouvelle référence à la liste en mémoire, après
        validation minimale des champs."""
        titre = self.var_titre.get().strip()
        auteurs = self.var_auteurs.get().strip()
        annee = self.var_annee.get().strip()
        mots_cles = self.var_mots_cles.get().strip()
        type_doc = self.var_type_doc.get().strip()
        if not titre:
            messagebox.showwarning("Saisie incomplète",
                "Le champ 'Titre' est obligatoire.", parent=self.master)
            return
        nouvelle_ref = {"titre": titre, "auteurs": auteurs, "annee": annee,
            "mots_cles": mots_cles, "type_doc": type_doc}
        self.references.append(nouvelle_ref)
        self.reinitialiser_filtre()
        self.effacer_champs()

    def sauvegarder(self) -> None:
        """Sauvegarde la liste de références dans le fichier CSV."""
        try:
            sauvegarder_bibliotheque(self.chemin_csv, self.references)
        except (OSError, UnicodeError, csv.Error, ValueError) as erreur:
            messagebox.showerror("Sauvegarde impossible", str(erreur),
                parent=self.master)
            return
        messagebox.showinfo("Sauvegarde",
            "Bibliothèque sauvegardée avec succès.", parent=self.master)

    def appliquer_filtre(self) -> None:
        """Filtre la liste de références selon une chaîne présente dans le
        titre, les auteurs ou les mots_cles."""
        mot = self.var_filtre.get().strip().casefold()
        if not mot:
            self._rafraichir_tableau(self.references)
            return
        refs_filtrees = []
        for ref in self.references:
            titre = ref.get("titre", "").casefold()
            auteurs = ref.get("auteurs", "").casefold()
            mots = ref.get("mots_cles", "").casefold()
            if mot in titre or mot in auteurs or mot in mots:
                refs_filtrees.append(ref)
        self._rafraichir_tableau(refs_filtrees)

    def reinitialiser_filtre(self) -> None:
        """Réaffiche l'ensemble des références sans filtrage."""
        self.var_filtre.set("")
        self._rafraichir_tableau(self.references)

def main() -> None:
    """Point d'entrée principal : création de la fenêtre Tk et lancement
    de l'application."""
    racine = tk.Tk()
    try:
        app = ApplicationBibliotheque(master=racine,
            chemin_csv=CHEMIN_FICHIER)
    except (OSError, UnicodeError, csv.Error, ValueError) as erreur:
        messagebox.showerror("Ouverture impossible", str(erreur),
            parent=racine)
        racine.destroy()
    else:
        racine.mainloop()

if __name__ == "__main__":
    main()
