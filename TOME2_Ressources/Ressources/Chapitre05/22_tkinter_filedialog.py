import tkinter as tk
from tkinter import filedialog, messagebox

def ouvrir_fichier():
    """Lit un fichier UTF-8 ; conserve l'affichage en cas d'échec."""
    chemin = filedialog.askopenfilename(parent=racine,
        title="Ouvrir un fichier texte", filetypes=[("Fichiers texte",
        "*.txt"), ("Tous les fichiers", "*")])
    if not chemin:  # L'utilisateur a annulé la sélection.
        return
    try:
        with open(chemin, "r", encoding="utf-8") as fichier:
            contenu = fichier.read()
    except (OSError, UnicodeError) as erreur:
        messagebox.showerror("Lecture impossible", str(erreur),
            parent=racine)
        return
    # L'affichage ne change qu'après une lecture entièrement réussie.
    zone_texte.delete("1.0", tk.END)
    zone_texte.insert("1.0", contenu)

racine = tk.Tk()
racine.title("Lecture d'un fichier texte")
zone_texte = tk.Text(racine, wrap="word", width=46, height=10)
zone_texte.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
tk.Button(racine, text="Ouvrir un fichier", command=ouvrir_fichier).pack(
    pady=5)
racine.mainloop()
