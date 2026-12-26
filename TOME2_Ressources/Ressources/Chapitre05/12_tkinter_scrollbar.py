import tkinter as tk

def ajouter_texte():
    """Insère assez de lignes pour rendre le défilement observable."""
    for i in range(30):
        zone_texte.insert(tk.END, f"Ligne de texte exemple {i}\n")

racine = tk.Tk()
barre_defilement = tk.Scrollbar(racine)
barre_defilement.pack(side=tk.RIGHT, fill=tk.Y)

zone_texte = tk.Text(racine, wrap=tk.WORD, width=44, height=8,
    yscrollcommand=barre_defilement.set)
zone_texte.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

barre_defilement.config(command=zone_texte.yview)
ajouter_texte()

racine.mainloop()
