import tkinter as tk

LARGEUR, HAUTEUR = 400, 400
DELAI = 30  # Délai minimal demandé, en millisecondes.
dx, dy = 3, 2  # Déplacements en pixels par mise à jour.
identifiant_animation = None

def animer():
    """Déplace la balle en conservant sa boîte englobante dans le canevas."""
    global dx, dy, identifiant_animation
    # La boîte englobante tient aussi compte du contour de la balle.
    x1, y1, x2, y2 = canevas.bbox(balle)
    if x1 + dx < 0 or x2 + dx > LARGEUR:
        dx = -dx
    if y1 + dy < 0 or y2 + dy > HAUTEUR:
        dy = -dy
    canevas.move(balle, dx, dy)
    # after programme un seul appel : c'est cette reprogrammation qui répète.
    identifiant_animation = racine.after(DELAI, animer)

def fermer():
    """Annule le prochain déplacement avant de détruire la fenêtre."""
    if identifiant_animation is not None:
        racine.after_cancel(identifiant_animation)
    racine.destroy()

racine = tk.Tk()
racine.title("Animation d'une balle")
canevas = tk.Canvas(racine, width=LARGEUR, height=HAUTEUR, bg="white",
    highlightthickness=0)
canevas.pack()
balle = canevas.create_oval(180, 180, 220, 220, fill="gray35", width=2)
racine.protocol("WM_DELETE_WINDOW", fermer)
animer()
racine.mainloop()
