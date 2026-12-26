import tkinter as tk

racine = tk.Tk()
def lors_du_clic_du_bouton():
    """Signale l'activation du bouton dans la console."""
    print("Bouton cliqué !")

bouton = tk.Button(racine, text="Cliquez-moi",
    command=lors_du_clic_du_bouton)
bouton.pack()
racine.mainloop()
