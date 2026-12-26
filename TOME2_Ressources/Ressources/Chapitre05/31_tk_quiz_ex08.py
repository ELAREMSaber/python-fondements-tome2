import tkinter as tk
from tkinter import ttk, messagebox
from time import monotonic
from math import ceil

class ApplicationQuiz:
    """Questionnaire à choix multiples avec score et minuteur."""

    def __init__(self, racine, horloge=monotonic):
        self.racine = racine
        self.racine.title("Questionnaire lycée")
        self.horloge = horloge
        self.quiz_termine = False
        self.racine.protocol("WM_DELETE_WINDOW", self.fermer)
        self.questions = [
            {
                "question": "Quelle est la capitale de la France ?",
                "options": ["Londres", "Berlin", "Paris", "Madrid"],
                "reponse": 2,
            },
            {
                "question": (
                    "Quel gaz fournit le carbone fixé par les plantes "
                    "lors de la photosynthèse ?"),
                "options": ["Oxygène", "Dioxyde de carbone",
                            "Azote", "Hélium"],
                "reponse": 1,
            },
            {
                "question": "Combien vaut 7 x 8 ?",
                "options": ["48", "54", "56", "64"],
                "reponse": 2,
            },
        ]
        self.nombre_questions = len(self.questions)
        self.indice_question = 0
        self.score = 0
        self.question_validee = False
        self.duree_question = 15
        self.temps_restant = self.duree_question
        self.identifiant_minuteur = None
        cadre_entete = tk.Frame(self.racine)
        cadre_entete.pack(fill=tk.X, padx=10, pady=8)
        self.etiquette_progression = tk.Label(cadre_entete, text="",
            font=("Arial", 11, "bold"))
        self.etiquette_progression.pack(side=tk.LEFT)
        self.etiquette_score = tk.Label(cadre_entete, text="Score : 0",
            font=("Arial", 11))
        self.etiquette_score.pack(side=tk.LEFT, padx=15)
        self.etiquette_minuteur = tk.Label(cadre_entete, text="",
            font=("Arial", 11))
        self.etiquette_minuteur.pack(side=tk.RIGHT)
        self.etiquette_question = tk.Label(self.racine, text="",
            wraplength=480, justify=tk.LEFT, font=("Arial", 12))
        self.etiquette_question.pack(fill=tk.X, padx=10, pady=(0, 10))
        self.reponse_choisie = tk.StringVar(master=racine, value="")
        cadre_options = tk.Frame(self.racine)
        cadre_options.pack(fill=tk.X, padx=10, pady=6)
        self.boutons_radio = []
        for indice in range(4):
            bouton = ttk.Radiobutton(cadre_options, text="",
                variable=self.reponse_choisie, value=str(indice))
            bouton.pack(fill=tk.X, anchor=tk.W, pady=2)
            self.boutons_radio.append(bouton)
        cadre_actions = tk.Frame(self.racine)
        cadre_actions.pack(fill=tk.X, padx=10, pady=8)
        self.bouton_soumettre = tk.Button(cadre_actions, text="Soumettre",
            command=self.soumettre)
        self.bouton_soumettre.pack(side=tk.LEFT)
        self.bouton_suivant = tk.Button(cadre_actions, text="Suivant",
            command=self.question_suivante, state=tk.DISABLED)
        self.bouton_suivant.pack(side=tk.RIGHT)
        self.etiquette_retour = tk.Label(self.racine, text="",
            font=("Arial", 11))
        self.etiquette_retour.pack(fill=tk.X, padx=10, pady=(4, 10))
        self.afficher_question()
        self.redemarrer_minuteur()

    def afficher_question(self):
        """Affiche la question courante et ses quatre réponses possibles."""
        question = self.questions[self.indice_question]

        self.etiquette_question.config(text=question["question"])

        for indice, option in enumerate(question["options"]):
            self.boutons_radio[indice].config(text=option, state=tk.NORMAL)

        self.reponse_choisie.set("")
        self.question_validee = False

        self.bouton_soumettre.config(state=tk.NORMAL)
        self.bouton_suivant.config(state=tk.DISABLED)

        self.etiquette_retour.config(text="")
        self.etiquette_progression.config(
            text=f"Question {self.indice_question + 1}/"
            f"{self.nombre_questions}")

    def soumettre(self):
        """Valide la réponse sélectionnée et met à jour le score."""
        if self.question_validee or self.quiz_termine:
            return
        if self.horloge() >= self.echeance:
            self.expirer_question()
            return

        choix = self.reponse_choisie.get()

        if choix == "":
            messagebox.showwarning("Attention",
                "Veuillez sélectionner une réponse avant de soumettre.")
            return

        question = self.questions[self.indice_question]
        indice_reponse = int(choix)
        indice_correct = question["reponse"]

        if indice_reponse == indice_correct:
            self.score += 1
            self.etiquette_retour.config(text="Réponse correcte.")
        else:
            bonne_reponse = question["options"][indice_correct]
            self.etiquette_retour.config(
                text=f"Réponse incorrecte. Bonne réponse : {bonne_reponse}.")

        self.etiquette_score.config(text=f"Score : {self.score}")
        self.question_validee = True

        self.bouton_soumettre.config(state=tk.DISABLED)
        self.bouton_suivant.config(state=tk.NORMAL)

        for bouton in self.boutons_radio:
            bouton.config(state=tk.DISABLED)
        self.arreter_minuteur()

    def question_suivante(self):
        """Passe à la question suivante ou termine le quiz."""
        if not self.question_validee or self.quiz_termine:
            return
        self.indice_question += 1

        if self.indice_question < self.nombre_questions:
            self.afficher_question()
            self.redemarrer_minuteur()
        else:
            self.terminer_quiz()

    def redemarrer_minuteur(self):
        """Fixe l'échéance à partir de l'horloge monotone."""
        self.arreter_minuteur()
        self.echeance = self.horloge() + self.duree_question
        self.actualiser_minuteur()

    def actualiser_minuteur(self):
        """Actualise l'affichage à partir de l'échéance."""
        self.identifiant_minuteur = None
        if self.question_validee or self.quiz_termine:
            return
        self.temps_restant = max(0, ceil(self.echeance - self.horloge()))
        self.etiquette_minuteur.config(
            text=f"Temps restant : {self.temps_restant} s")
        if self.temps_restant == 0:
            self.expirer_question()
        else:
            self.identifiant_minuteur = self.racine.after(100,
                self.actualiser_minuteur)

    def expirer_question(self):
        """Clôt la question sans attribuer de point après son échéance."""
        self.arreter_minuteur()
        self.question_validee = True
        question = self.questions[self.indice_question]
        bonne_reponse = question["options"][question["reponse"]]
        self.etiquette_retour.config(
            text=f"Temps écoulé. Bonne réponse : {bonne_reponse}.")
        self.etiquette_minuteur.config(text="Temps restant : 0 s")
        self.bouton_soumettre.config(state=tk.DISABLED)
        self.bouton_suivant.config(state=tk.NORMAL)
        for bouton in self.boutons_radio:
            bouton.config(state=tk.DISABLED)

    def fermer(self):
        """Annule le rappel programmé avant de détruire la fenêtre."""
        self.arreter_minuteur()
        self.racine.destroy()

    def arreter_minuteur(self):
        """Arrête le minuteur lorsqu'il est actif."""
        if self.identifiant_minuteur is not None:
            self.racine.after_cancel(self.identifiant_minuteur)
            self.identifiant_minuteur = None

    def terminer_quiz(self):
        """Affiche le score final et désactive l'interface."""
        self.arreter_minuteur()

        self.quiz_termine = True
        self.etiquette_question.config(text="Questionnaire terminé.")
        self.etiquette_retour.config(
            text=f"Score final : {self.score}/{self.nombre_questions}")
        self.etiquette_minuteur.config(text="")

        self.bouton_soumettre.config(state=tk.DISABLED)
        self.bouton_suivant.config(state=tk.DISABLED)

        for bouton in self.boutons_radio:
            bouton.config(state=tk.DISABLED)

if __name__ == "__main__":
    racine = tk.Tk()
    application = ApplicationQuiz(racine)
    racine.mainloop()
