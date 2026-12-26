import tkinter as tk

def traiter_clic(evenement):
    """Affiche la position du clic et donne le clavier au canevas."""
    canevas.focus_set()
    print(f"Clic : x={evenement.x}, y={evenement.y}")

def traiter_touche(evenement):
    """Affiche le symbole de la touche reçue par le canevas."""
    print(f"Touche : {evenement.keysym}")

racine = tk.Tk()
racine.title("Événements de souris et de clavier")
canevas = tk.Canvas(racine, width=400, height=180)
canevas.pack(padx=10, pady=10)
canevas.create_text(200, 90,
    text="Cliquez ici, puis appuyez sur une touche.")
# Les deux fonctions ne consultent que les attributs utiles à leur événement.
canevas.bind("<Button-1>", traiter_clic)
canevas.bind("<KeyPress>", traiter_touche)
racine.mainloop()
