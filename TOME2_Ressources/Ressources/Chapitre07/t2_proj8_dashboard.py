import math
import tkinter as tk
from tkinter import ttk
from collections import deque
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import numpy as np

class TableauDeBordTempsReel(tk.Tk):
    """Fenêtre principale du tableau de bord temps réel."""
    FENETRE_LISSAGE = 5  # Cinq points au pas de 0,1 s.

    def __init__(self, interval_ms: int = 100,
        taille_fenetre: int = 200) -> None:
        """interval_ms : délai (en millisecondes) entre deux mises à jour.
        taille_fenetre : nombre maximal de points visualisés."""
        if type(interval_ms) is not int or interval_ms <= 0:
            raise ValueError(
                "interval_ms doit être un entier strictement positif.")
        if type(taille_fenetre) is not int or taille_fenetre <= 0:
            raise ValueError(
                "taille_fenetre doit être un entier strictement positif.")
        super().__init__()
        self.title("Tableau de bord temps réel (simulation d'expérience)")
        self.resizable(False, False)
        # Paramètres de simulation
        self.interval_ms = interval_ms
        self.taille_fenetre = taille_fenetre
        self.dt = interval_ms / 1000.0  # pas de temps en secondes
        self.t_courant = 0.0
        # Données stockées dans des deque (fenêtre glissante)
        self.temps: deque[float] = deque(maxlen=taille_fenetre)
        self.signal_brut: deque[float] = deque(maxlen=taille_fenetre)
        self.signal_lisse: deque[float] = deque(maxlen=taille_fenetre)
        # L'historique du filtre est indépendant du nombre de points affichés.
        self._historique_lissage: deque[float] = deque(
            maxlen=self.FENETRE_LISSAGE)
        # État de l'acquisition et identifiant du rappel planifié
        self.en_cours = False
        self._id_after: str | None = None
        # Générateur aléatoire reproductible
        self.rng = np.random.default_rng(seed=1234)
        # Compteur d'itérations pour les impressions textuelles
        self.compteur_iterations = 0
        # Construction de l'interface
        self._creer_widgets()
        self._configurer_graphe()
        self.protocol("WM_DELETE_WINDOW", self.fermer)
    # Interface graphique
    def _creer_widgets(self) -> None:
        """Assemble les commandes et la zone de tracé."""
        self._creer_commandes()
        self._creer_zone_trace()

    def _creer_commandes(self) -> None:
        """Construit les boutons et l'indication d'état."""
        frame_haut = ttk.Frame(self)
        frame_haut.pack(side=tk.TOP, fill=tk.X, padx=10, pady=5)
        # Boutons de contrôle
        self.bouton_start = ttk.Button(frame_haut, text="Démarrer",
            command=self.demarrer)
        self.bouton_stop = ttk.Button(frame_haut, text="Arrêter",
            command=self.arreter)
        self.bouton_reset = ttk.Button(frame_haut, text="Réinitialiser",
            command=self.reinitialiser)
        self.bouton_start.pack(side=tk.LEFT, padx=5)
        self.bouton_stop.pack(side=tk.LEFT, padx=5)
        self.bouton_reset.pack(side=tk.LEFT, padx=5)
        # Étiquette d'état
        self.label_etat = ttk.Label(frame_haut, text="État : en attente",
            font=("Helvetica", 10))
        self.label_etat.pack(side=tk.RIGHT, padx=5)

    def _creer_zone_trace(self) -> None:
        """Crée la figure, ses courbes et le canevas intégré à Tk."""
        # Cadre pour le graphique
        frame_graph = ttk.Frame(self)
        frame_graph.pack(side=tk.TOP, fill=tk.BOTH, expand=True, padx=10,
            pady=5)
        # Figure matplotlib
        self.fig = Figure(figsize=(7, 4))
        self.ax = self.fig.add_subplot(111)
        self.ax.set_xlabel("Temps [s]", fontweight="bold")
        self.ax.set_ylabel("Amplitude (unités arbitraires)",
            fontweight="bold")
        self.ax.set_title(
            "Acquisition simulée - rafraîchissement périodique",
            fontweight="bold")
        self.ax.grid(True)
        # Courbes initialisées (lignes vides)
        (self.ligne_brute,) = self.ax.plot([], [], linestyle="-", marker="o",
            markersize=3.0, linewidth=1.1, color="0.15",
            label="mesure brute")
        (self.ligne_lisse,) = self.ax.plot([], [], linestyle="--",
            marker="s", markersize=3.0, linewidth=1.1, color="0.55",
            label="moyenne glissante")
        leg = self.ax.legend()
        if leg is not None:
            for txt in leg.get_texts():
                txt.set_fontweight("bold")
        # Intégration dans tkinter
        self.canvas = FigureCanvasTkAgg(self.fig, master=frame_graph)
        self.canvas.draw()
        self.canvas.get_tk_widget().pack(side=tk.TOP, fill=tk.BOTH,
            expand=True)

    def _configurer_graphe(self) -> None:
        """Configuration initiale de l'échelle du graphique."""
        self.ax.set_xlim(0.0, max(1.0, self.dt * self.taille_fenetre))
        self.ax.set_ylim(-2.0, 2.0)
    # Contrôle de l'acquisition
    def demarrer(self) -> None:
        """Lance l'acquisition si elle n'est pas déjà en cours."""
        if not self.en_cours:
            self.en_cours = True
            self.label_etat.config(text="État : acquisition en cours")
            self._planifier_mise_a_jour()

    def arreter(self) -> None:
        """Suspend l'acquisition et annule le rappel encore planifié."""
        self.en_cours = False
        self._annuler_mise_a_jour()
        self.label_etat.config(text="État : acquisition en pause")

    def fermer(self) -> None:
        """Annule le rappel avant de détruire la fenêtre."""
        self.en_cours = False
        self._annuler_mise_a_jour()
        self.destroy()

    def reinitialiser(self) -> None:
        """Réinitialise les données, le temps et le générateur aléatoire."""
        self.en_cours = False
        self._annuler_mise_a_jour()
        self.t_courant = 0.0
        self.rng = np.random.default_rng(seed=1234)
        self.temps.clear()
        self.signal_brut.clear()
        self.signal_lisse.clear()
        self._historique_lissage.clear()
        self.compteur_iterations = 0
        self._configurer_graphe()
        self._mettre_a_jour_courbes()
        self.label_etat.config(text="État : réinitialisé")
    # Simulation de la mesure et mise à jour du graphique
    def _planifier_mise_a_jour(self) -> None:
        """Planifie un unique nouvel appel à la méthode de mise à jour."""
        if self.en_cours and self._id_after is None:
            self._id_after = self.after(self.interval_ms,
                self._mettre_a_jour)

    def _annuler_mise_a_jour(self) -> None:
        """Annule le rappel planifié, s'il existe encore."""
        if self._id_after is not None:
            self.after_cancel(self._id_after)
            self._id_after = None

    def _simuler_mesure(self, t: float) -> float:
        """Simule une mesure à l'instant t. Exemple : oscillation amortie
        + bruit gaussien."""
        # Paramètres du signal
        frequence = 0.5  # Hz
        taux_amortissement = 0.02  # taux exponentiel [s^-1]
        omega = 2.0 * math.pi * frequence
        signal_ideal = (math.exp(-taux_amortissement * t)
            * math.sin(omega * t))
        bruit = self.rng.normal(loc=0.0, scale=0.1)
        return signal_ideal + bruit

    def _calculer_moyenne_glissante(self, valeurs: list[float],
        fenetre: int = FENETRE_LISSAGE) -> float:
        """Calcule une moyenne glissante simple sur les dernières
        'fenetre' valeurs. Au démarrage, moyenne seulement les valeurs
        disponibles."""
        if type(fenetre) is not int or fenetre < 1:
            raise ValueError(
                "fenetre doit être un entier strictement positif.")
        if not valeurs:
            return 0.0
        taille = min(len(valeurs), fenetre)
        sous_ensemble = valeurs[-taille:]
        return float(sum(sous_ensemble) / taille)

    def _mettre_a_jour(self) -> None:
        """Génère un nouveau point de mesure et met à jour le graphique."""
        # Le rappel en cours vient d'être consommé.
        self._id_after = None
        if not self.en_cours:
            return
        # Temps suivant
        self.t_courant += self.dt
        nouvelle_mesure = self._simuler_mesure(self.t_courant)
        # Mise à jour des deques
        self.temps.append(self.t_courant)
        self.signal_brut.append(nouvelle_mesure)
        self._historique_lissage.append(nouvelle_mesure)
        # Calcul de la moyenne glissante sur les valeurs brutes
        moyenne = self._calculer_moyenne_glissante(
            list(self._historique_lissage), fenetre=self.FENETRE_LISSAGE)
        self.signal_lisse.append(moyenne)
        # Mise à jour des courbes
        self._mettre_a_jour_courbes()
        # Mise à jour de l'état texte (interface)
        nb_points = len(self.temps)
        self.label_etat.config(text=(
            f"État : acquisition en cours | points = {nb_points}, "
            f"t = {self.t_courant:.1f} s"))
        # Sortie textuelle périodique dans la console
        self.compteur_iterations += 1
        if self.compteur_iterations % 10 == 0:
            print(f"[INFO] t = {self.t_courant:.2f} s, "
                f"mesure brute = {nouvelle_mesure:.3f}, "
                f"moyenne glissante = {moyenne:.3f}")
        # Planification de l'appel suivant
        self._planifier_mise_a_jour()

    def _mettre_a_jour_courbes(self) -> None:
        """Met à jour les données des courbes et demande leur nouveau
        tracé."""
        if self.temps:
            t_min = max(0.0, self.temps[0])
            t_max = self.temps[-1]
            self.ax.set_xlim(t_min, t_max if t_max > t_min else t_min + 1.0)
        self.ligne_brute.set_data(self.temps, self.signal_brut)
        self.ligne_lisse.set_data(self.temps, self.signal_lisse)
        # Ajustement vertical simple
        if self.signal_brut:
            maxi = max(max(self.signal_brut), max(self.signal_lisse))
            mini = min(min(self.signal_brut), min(self.signal_lisse))
            marge = 0.2 * (maxi - mini + 1e-3)
            self.ax.set_ylim(mini - marge, maxi + marge)
        self.canvas.draw_idle()

def main() -> None:
    app = TableauDeBordTempsReel(interval_ms=100, taille_fenetre=200)
    app.mainloop()

if __name__ == "__main__":
    main()
