import tkinter as tk

racine = tk.Tk()
zone_texte = tk.Text(racine, height=10, width=40)
zone_texte.insert("1.0", "Première ligne de notes.\n"
    "Une seconde ligne peut être ajoutée.")
zone_texte.pack(padx=8, pady=8)
racine.mainloop()
