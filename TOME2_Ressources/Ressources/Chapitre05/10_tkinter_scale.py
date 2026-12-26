import tkinter as tk

racine = tk.Tk()
curseur = tk.Scale(racine, from_=0, to=100, length=180)
curseur.pack()
racine.mainloop()
