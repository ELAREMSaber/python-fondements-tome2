import tkinter as tk
from tkinter import ttk

racine = tk.Tk()
choix = tk.StringVar(master=racine)

radio_a = ttk.Radiobutton(racine, text="Option A", variable=choix, value="A")
radio_b = ttk.Radiobutton(racine, text="Option B", variable=choix, value="B")
radio_a.pack(padx=10, pady=4)
radio_b.pack(padx=10, pady=4)
racine.mainloop()
