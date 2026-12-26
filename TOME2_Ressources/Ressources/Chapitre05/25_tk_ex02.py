import tkinter as tk

def dessiner_ligne(canevas, x1, y1, x2, y2):
    """Trace un segment entre deux points du canevas."""
    canevas.create_line(x1, y1, x2, y2, width=2)

def dessiner_rectangle(canevas, coin_haut_gauche, coin_bas_droit):
    """Dessine un rectangle à partir de deux coins opposés."""
    x1, y1 = coin_haut_gauche
    x2, y2 = coin_bas_droit

    dessiner_ligne(canevas, x1, y1, x2, y1)
    dessiner_ligne(canevas, x2, y1, x2, y2)
    dessiner_ligne(canevas, x2, y2, x1, y2)
    dessiner_ligne(canevas, x1, y2, x1, y1)

def dessiner_triangle(canevas, sommet1, sommet2, sommet3):
    """Dessine un triangle à partir de ses trois sommets."""
    dessiner_ligne(canevas, *sommet1, *sommet2)
    dessiner_ligne(canevas, *sommet2, *sommet3)
    dessiner_ligne(canevas, *sommet3, *sommet1)

def dessiner_maison(canevas, x, y, largeur, hauteur):
    """Construit une façade et son toit à partir des mêmes dimensions."""
    dessiner_rectangle(canevas, (x, y), (x + largeur, y + hauteur))
    sommet_toit = (x + largeur / 2, y - 2 * hauteur / 3)
    dessiner_triangle(canevas, (x, y), sommet_toit, (x + largeur, y))

racine = tk.Tk()
racine.title("Construction de formes avancées")

canevas = tk.Canvas(racine, bg="white", width=500, height=500)
canevas.pack(pady=20)

dessiner_maison(canevas, 100, 120, 200, 130)
dessiner_maison(canevas, 350, 350, 100, 60)

racine.mainloop()
