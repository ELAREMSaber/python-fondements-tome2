import tkinter as tk

# Fonction appelée lorsque la souris entre dans l'étiquette
def entrer_sur_etiquette(evenement):
    """Signale l'entrée du pointeur sur l'étiquette."""
    print("La souris est entrée sur l'étiquette.")

# Fonction appelée lorsque la souris quitte l'étiquette
def quitter_etiquette(evenement):
    """Signale la sortie du pointeur de l'étiquette."""
    print("La souris a quitté l'étiquette.")

racine = tk.Tk()

etiquette = tk.Label(racine, text="Survolez-moi avec la souris")
etiquette.pack(padx=40, pady=30)

# Lier les événements <Enter> et <Leave> aux fonctions correspondantes
etiquette.bind("<Enter>", entrer_sur_etiquette)
etiquette.bind("<Leave>", quitter_etiquette)

racine.mainloop()
