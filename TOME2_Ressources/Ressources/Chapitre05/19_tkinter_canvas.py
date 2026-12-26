import tkinter as tk

racine = tk.Tk()

# Création d'un canevas (zone de dessin) de 400x400 pixels
toile = tk.Canvas(racine, width=400, height=400)
toile.pack()

# Dessiner un disque clair, avec un contour distinct.
toile.create_oval(100, 100, 300, 300, fill="gray80", width=2)

# Tracer une diagonale sombre.
toile.create_line(100, 100, 300, 300, fill="black", width=2)

# Placer le libellé sous le disque pour ne pas croiser la ligne.
toile.create_text(200, 340, text="Bonjour, Canvas !", fill="black")

racine.mainloop()
