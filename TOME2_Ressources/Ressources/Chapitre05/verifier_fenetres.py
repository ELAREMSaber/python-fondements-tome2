"""Contrôle bref de création des fenêtres des chapitres 5 et 7.

Avec un affichage X existant : python verifier_fenetres.py
Sous Linux avec Xvfb installé : xvfb-run -a python verifier_fenetres.py

Chaque programme tourne dans un processus et un dossier temporaire distincts.
Les dialogues modaux sont neutralisés et la boucle est arrêtée après 250 ms.
Ce contrôle détecte les erreurs de construction et des premiers rappels.
Il ne remplace pas la vérification des interactions, du rendu et des dialogues.
"""

from pathlib import Path
import os
import subprocess
import sys
import tempfile


EXECUTER = r'''
from pathlib import Path
import runpy
import sys
import tkinter as tk
from tkinter import messagebox

erreurs = []
def rapporter(self, type_erreur, erreur, trace):
    erreurs.append(f"{type_erreur.__name__}: {erreur}")
tk.Tk.report_callback_exception = rapporter
for nom in ("showinfo", "showwarning", "showerror"):
    setattr(messagebox, nom, lambda *args, **kwargs: None)
for nom in ("askyesno", "askokcancel", "askretrycancel", "askyesnocancel"):
    setattr(messagebox, nom, lambda *args, **kwargs: False)

boucle_initiale = tk.Misc.mainloop
def boucle_courte(self, n=0):
    self.update_idletasks()
    self.after(250, self.quit)
    boucle_initiale(self, n)
    self.destroy()
tk.Misc.mainloop = boucle_courte

chemin = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(chemin.parent))
runpy.run_path(str(chemin), run_name="__main__")
if tk._default_root is not None:
    tk._default_root.update_idletasks()
    tk._default_root.destroy()
if erreurs:
    raise RuntimeError(" ; ".join(erreurs))
'''


def main():
    import tkinter as tk
    try:
        racine = tk.Tk()
        racine.destroy()
    except tk.TclError as erreur:
        print("Affichage Tk indisponible. Sous Linux, lancer avec xvfb-run.",
              file=sys.stderr)
        print(erreur, file=sys.stderr)
        return 2
    dossier = Path(__file__).resolve().parent
    fichiers = sorted(dossier.glob("[0-9][0-9]_*.py"))
    fichiers += [dossier / "tkinter_listes_choix.py",
                 dossier / "calcul_par_lots.py"]
    dossier7 = dossier.parent / "Chapitre07"
    fichiers += [dossier7 / "t2_proj7_biblio_tkinter.py",
                 dossier7 / "t2_proj8_dashboard.py"]
    echecs = []
    environnement = dict(os.environ, MPLBACKEND="Agg",
                         PYTHONDONTWRITEBYTECODE="1")
    for fichier in fichiers:
        with tempfile.TemporaryDirectory() as travail:
            try:
                resultat = subprocess.run([sys.executable, "-c", EXECUTER,
                    str(fichier)], cwd=travail, env=environnement,
                    capture_output=True, text=True, timeout=15)
                if resultat.returncode:
                    echecs.append((fichier.name, resultat.stderr.strip()))
                else:
                    print(f"Création vérifiée : {fichier.name}")
            except subprocess.TimeoutExpired:
                echecs.append((fichier.name, "Délai de contrôle dépassé"))
    for nom, message in echecs:
        print(f"ÉCHEC {nom}: {message}", file=sys.stderr)
    print(f"Fenêtres vérifiées : {len(fichiers) - len(echecs)}/{len(fichiers)}")
    return int(bool(echecs))


if __name__ == "__main__":
    raise SystemExit(main())
