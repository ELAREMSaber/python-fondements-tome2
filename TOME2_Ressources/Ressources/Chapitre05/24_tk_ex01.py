import math
import tkinter as tk

def dessiner_ligne(canevas, x1, y1, x2, y2):
    """Trace un segment entre deux points du canevas."""
    canevas.create_line(x1, y1, x2, y2, width=2)

def sommets_reguliers(centre_x, centre_y, rayon, nombre):
    """Sommets d'un polygone régulier, à partir du point supérieur."""
    points = []
    for k in range(nombre):
        angle = -math.pi / 2 + 2 * math.pi * k / nombre
        points.append((centre_x + rayon * math.cos(angle),
                       centre_y + rayon * math.sin(angle)))
    return points

racine = tk.Tk()
racine.title("Dessin avec des lignes")
canevas = tk.Canvas(racine, bg="white", width=400, height=400)
canevas.pack(pady=20)

points = sommets_reguliers(200, 210, 150, 5)
for k in range(5):
    x1, y1 = points[(2 * k) % 5]
    x2, y2 = points[(2 * (k + 1)) % 5]
    dessiner_ligne(canevas, x1, y1, x2, y2)

racine.mainloop()
