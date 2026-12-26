"""Tests des invariants et des cas limites des projets du chapitre 7.

Lancer : python -m unittest -v test_projets
Les tests de la logique du serpent exigent pygame ; ils n'ouvrent pas de fenêtre.
"""
import contextlib
import copy
import importlib.util
import io
import math
import os
import random
import stat
import subprocess
import sys
import tempfile
import unittest
from collections import deque
from pathlib import Path
from types import SimpleNamespace, MethodType

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

import structures_avancees as structures
import t2_proj1_generate_data as donnees1
import t2_proj1_eda_script as analyse1
import t2_proj2_generate_data as donnees2
import t2_proj2_analyse_multicapteurs as analyse2
import t2_proj4_sudoku_solver as sudoku
import t2_proj6_graphes as graphes
import t2_proj6_demo_transport as transport
import t2_proj7_biblio_tkinter as biblio
import t2_proj8_dashboard as tableau
import t2_proj10_generate_series as temperatures
import t2_proj10_time_series_regression as prevision
import t2_proj11_tabular_classif_solution as classification
import t2_proj12_sentiment as sentiment

try:
    import t2_proj9_snake as serpent
except ModuleNotFoundError as erreur:
    if erreur.name != "pygame":
        raise
    serpent = None

RACINE = Path(__file__).resolve().parent


class TestDonnees(unittest.TestCase):
    def test_generation_reproductible(self):
        pd.testing.assert_frame_equal(donnees1.generer_donnees(), donnees1.generer_donnees())
        pd.testing.assert_frame_equal(donnees2.generer_series_multicapteurs(), donnees2.generer_series_multicapteurs())

    def test_parametres_invalides(self):
        for fonction in (donnees1.generer_donnees, donnees2.generer_series_multicapteurs):
            for nombre in (0, 1, True, 2.5):
                with self.subTest(nombre=nombre), self.assertRaises(ValueError):
                    fonction(n_points=nombre)
            for pas in (0, -1, float("nan"), float("inf")):
                with self.subTest(pas=pas), self.assertRaises(ValueError):
                    fonction(dt=pas)

    def test_perturbations_et_copie(self):
        df = donnees1.generer_donnees(n_points=20)
        original = df.copy(deep=True)
        for fonction in (donnees1.introduire_valeurs_manquantes, donnees1.introduire_outliers):
            pd.testing.assert_frame_equal(fonction(df, 0), df)
            with self.assertRaises(ValueError):
                fonction(df, 1.1)
        altere = donnees1.introduire_valeurs_manquantes(df, 0.25)
        self.assertEqual(altere["mesure_1"].isna().sum(), 5)
        pd.testing.assert_frame_equal(df, original)

    def test_nettoyage_vide(self):
        df = pd.DataFrame({"temps": [0.0], "mesure_1": [np.nan], "mesure_2": [np.nan]})
        with contextlib.redirect_stdout(io.StringIO()), self.assertRaises(ValueError):
            analyse1.nettoyer_donnees(df)

    def test_correlation_constante(self):
        df = pd.DataFrame({"mesure_1": [0.1, 0.1, 0.1], "mesure_2": [1, 2, 3]})
        with self.assertRaises(ValueError):
            analyse1.tracer_relation(df)

    def test_moyenne_centree(self):
        df = donnees2.generer_series_multicapteurs(n_points=40)
        resultat = analyse2.ajouter_moyennes_glissantes(df, 25)
        serie = resultat["capteur_1_smooth"]
        self.assertTrue(serie.iloc[:12].isna().all())
        self.assertTrue(serie.iloc[-12:].isna().all())
        self.assertAlmostEqual(serie.iloc[12], df["capteur_1"].iloc[:25].mean())
        self.assertNotIn("capteur_1_smooth", df)
        for fenetre in (0, 41, 2.5, True):
            with self.assertRaises(ValueError):
                analyse2.ajouter_moyennes_glissantes(df, fenetre)

    def test_temps_irreguliers_refuses(self):
        df = donnees2.generer_series_multicapteurs(n_points=5)
        df.loc[2, "temps"] = df.loc[1, "temps"]
        with tempfile.TemporaryDirectory() as dossier:
            fichier = Path(dossier)/"mesures.csv"
            df.to_csv(fichier, index=False)
            with self.assertRaises(ValueError):
                analyse2.charger_donnees(str(fichier))


class TestSudoku(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        dossier = tempfile.TemporaryDirectory()
        cls.addClassCleanup(dossier.cleanup)
        subprocess.run([sys.executable, "-B", str(RACINE/"t2_proj4_generate_grille.py")],
                       cwd=dossier.name, check=True, capture_output=True, text=True)
        cls.chemin_grille = Path(dossier.name)/"grille_sudoku.txt"

    def test_solution_et_conservation_indices(self):
        grille = sudoku.lire_grille_depuis_fichier(str(self.chemin_grille))
        initiale = copy.deepcopy(grille)
        self.assertTrue(sudoku.resoudre_sudoku(grille))
        attendu = set(range(1, 10))
        for i in range(9):
            self.assertEqual(set(grille[i]), attendu)
            self.assertEqual({grille[j][i] for j in range(9)}, attendu)
            for j in range(9):
                if initiale[i][j]:
                    self.assertEqual(grille[i][j], initiale[i][j])
        for i in (0, 3, 6):
            for j in (0, 3, 6):
                self.assertEqual({grille[u][v] for u in range(i,i+3)
                                  for v in range(j,j+3)}, attendu)

    def test_grilles_invalides(self):
        alias = [[0]*9]*9
        self.assertFalse(sudoku.resoudre_sudoku(alias))
        grille = [[0]*9 for _ in range(9)]
        grille[0][0] = grille[0][1] = 1
        copie = copy.deepcopy(grille)
        self.assertFalse(sudoku.resoudre_sudoku(grille))
        self.assertEqual(grille, copie)

    def test_echec_restaure_grille(self):
        grille = sudoku.lire_grille_depuis_fichier(str(self.chemin_grille))
        grille[0][0] = 5
        self.assertTrue(sudoku.grille_est_coherente(grille))
        copie = copy.deepcopy(grille)
        self.assertFalse(sudoku.resoudre_sudoku(grille))
        self.assertEqual(grille, copie)


class TestStructures(unittest.TestCase):
    def test_tas_ordre_et_invariants(self):
        generateur = random.Random(42)
        tas = structures.TasBinaire()
        priorites = [generateur.randint(-8, 8) for _ in range(150)]
        for identifiant, priorite in enumerate(priorites):
            tas.inserer(priorite, {"numero": identifiant})
            for i in range(1, len(tas._donnees)):
                self.assertLessEqual(tas._donnees[(i-1)//2][0], tas._donnees[i][0])
        extraits = [tas.extraire_min()[0] for _ in priorites]
        self.assertEqual(extraits, sorted(priorites))
        self.assertTrue(tas.est_vide())

    def test_tas_vide_et_non_fini(self):
        tas = structures.TasBinaire()
        for operation in (tas.peek, tas.extraire_min):
            with self.assertRaises(IndexError):
                operation()
        for priorite in (math.inf, -math.inf, math.nan):
            with self.assertRaises(ValueError):
                tas.inserer(priorite, "a")
        self.assertTrue(tas.est_vide())

    def test_voisins_copie(self):
        graphe = structures.GrapheOriente()
        graphe.ajouter_arete("A", "B")
        graphe.voisins("A").append("C")
        self.assertEqual(graphe.voisins("A"), ["B"])
        self.assertEqual(graphe.voisins("absent"), [])

    def test_reseau(self):
        graphe = transport.construire_reseau_transport()
        self.assertEqual(graphes.parcours_largeur(graphe,"A"), ["A","B","C","D","E","F"])
        self.assertEqual(graphes.parcours_profondeur(graphe,"A"), ["A","B","C","D","F","E"])
        self.assertEqual(graphes.dijkstra(graphe,"A")[0],
                         {"A":0.0,"B":5.0,"C":8.0,"D":12.0,"E":16.0,"F":18.0})

    def test_predecesseurs_et_chemin(self):
        graphe = transport.construire_reseau_transport()
        distances, predecesseurs = graphes.dijkstra(graphe, "A")
        self.assertEqual(predecesseurs["A"], "A")
        chemin = ["F"]
        while chemin[-1] != "A":
            chemin.append(predecesseurs[chemin[-1]])
        chemin.reverse()
        cout = sum(next(p for v, p in graphe.voisins(u) if v == suivant)
                   for u, suivant in zip(chemin, chemin[1:]))
        self.assertEqual(cout, distances["F"])
        graphe.ajouter_sommet(None)
        distances, predecesseurs = graphes.dijkstra(graphe, None)
        self.assertEqual(predecesseurs, {None: None})
        self.assertEqual(distances[None], 0.0)
        self.assertEqual(distances["A"], math.inf)

    def test_cycles_arcs_paralleles_et_isolement(self):
        graphe = graphes.GrapheOrientePondere()
        for u,v,p in [("A","A",0),("A","B",3),("A","B",1),("B","A",0)]:
            graphe.ajouter_arete(u,v,p)
        graphe.ajouter_sommet("C")
        self.assertEqual(graphes.parcours_largeur(graphe,"A"), ["A","B"])
        self.assertEqual(graphes.dijkstra(graphe,"A")[0], {"A":0.0,"B":1.0,"C":math.inf})

    def test_poids_et_source_invalides(self):
        graphe = graphes.GrapheOrientePondere()
        for poids in (-1, math.inf, math.nan):
            with self.assertRaises(ValueError):
                graphe.ajouter_arete("A","B",poids)
        for fonction in (graphes.parcours_largeur, graphes.parcours_profondeur, graphes.dijkstra):
            with self.assertRaises(KeyError):
                fonction(graphe,"absent")

    def test_debordement_distances(self):
        graphe = graphes.GrapheOrientePondere()
        graphe.ajouter_arete("A","B",1e308)
        graphe.ajouter_arete("B","C",1e308)
        with self.assertRaises(OverflowError):
            graphes.dijkstra(graphe,"A")


class TestBibliotheque(unittest.TestCase):
    def test_sauvegarde_et_chargement(self):
        with tempfile.TemporaryDirectory() as dossier:
            fichier = str(Path(dossier)/"biblio.csv")
            self.assertEqual(biblio.charger_bibliotheque(fichier), [])
            references = [{"titre":'Étude "A", tome 2',"auteurs":"É. Exemple",
                           "annee":"2026","mots_cles":"a,b","type_doc":"Rapport"}]
            if os.name == "posix":
                Path(fichier).chmod(0o640)
            mode_initial = stat.S_IMODE(Path(fichier).stat().st_mode)
            biblio.sauvegarder_bibliotheque(fichier,references)
            self.assertEqual(biblio.charger_bibliotheque(fichier),references)
            self.assertEqual(stat.S_IMODE(Path(fichier).stat().st_mode),
                             mode_initial)
            sauvegarde = Path(fichier).read_bytes()
            invalide = dict(references[0],titre=" ")
            with self.assertRaises(ValueError):
                biblio.sauvegarder_bibliotheque(fichier,[invalide])
            self.assertEqual(Path(fichier).read_bytes(),sauvegarde)
            self.assertEqual(len(list(Path(dossier).glob("*.tmp"))),0)

    def test_csv_invalide(self):
        with tempfile.TemporaryDirectory() as dossier:
            fichier = Path(dossier)/"biblio.csv"
            for contenu in (
                "titre,titre,annee,mots_cles,type_doc\nA,A,2020,x,y\n",
                "titre,auteurs,annee,mots_cles,type_doc\nA,B,2020\n",
                "titre,auteurs,annee,mots_cles,type_doc\nA,B,2020,x,y,z\n",
            ):
                fichier.write_text(contenu)
                with self.assertRaises(ValueError):
                    biblio.charger_bibliotheque(str(fichier))


class TestAcquisition(unittest.TestCase):
    def test_moyenne_causale(self):
        fonction = tableau.TableauDeBordTempsReel._calculer_moyenne_glissante
        self.assertEqual(fonction(None,[1.0,2.0],15),1.5)
        self.assertEqual(fonction(None,list(range(20)),15),12.0)
        with self.assertRaises(ValueError):
            fonction(None,[1.0],0)

    def test_simulation_reproductible(self):
        objet = SimpleNamespace(rng=np.random.default_rng(1234))
        historique = deque(maxlen=15)
        temps = 0.0
        resultats = []
        for i in range(40):
            temps += 0.1
            valeur = tableau.TableauDeBordTempsReel._simuler_mesure(objet,temps)
            historique.append(valeur)
            if (i+1)%10==0:
                resultats.append((round(valeur,3),round(np.mean(historique),3)))
        self.assertEqual(resultats,[(0.034,0.638),(-0.100,-0.235),(-0.062,0.231),(-0.025,-0.263)])

    def test_fenetre_par_defaut_et_sorties(self):
        classe = tableau.TableauDeBordTempsReel
        self.assertEqual(classe.FENETRE_LISSAGE, 5)
        self.assertEqual(classe._calculer_moyenne_glissante(
            None, list(range(20))), 17.0)
        # Deux points affichés ne doivent pas réduire le filtre à deux points.
        objet = SimpleNamespace(
            en_cours=True, _id_after=None, dt=0.1, t_courant=0.0,
            FENETRE_LISSAGE=classe.FENETRE_LISSAGE,
            temps=deque(maxlen=2), signal_brut=deque(maxlen=2),
            signal_lisse=deque(maxlen=2),
            _historique_lissage=deque(maxlen=classe.FENETRE_LISSAGE),
            rng=np.random.default_rng(1234), compteur_iterations=0,
            label_etat=SimpleNamespace(config=lambda **options: None),
            _mettre_a_jour_courbes=lambda: None,
            _planifier_mise_a_jour=lambda: None)
        objet._simuler_mesure = MethodType(classe._simuler_mesure, objet)
        objet._calculer_moyenne_glissante = MethodType(
            classe._calculer_moyenne_glissante, objet)
        sortie = io.StringIO()
        with contextlib.redirect_stdout(sortie):
            for _ in range(40):
                classe._mettre_a_jour(objet)
        self.assertEqual(sortie.getvalue().splitlines(), [
            "[INFO] t = 1.00 s, mesure brute = 0.034, moyenne glissante = 0.545",
            "[INFO] t = 2.00 s, mesure brute = -0.100, moyenne glissante = -0.523",
            "[INFO] t = 3.00 s, mesure brute = -0.062, moyenne glissante = 0.484",
            "[INFO] t = 4.00 s, mesure brute = -0.025, moyenne glissante = -0.544"])
        self.assertEqual(len(objet._historique_lissage), 5)
        self.assertEqual(len(objet.signal_brut), 2)
        self.assertAlmostEqual(objet.signal_lisse[-1],
                               np.mean(objet._historique_lissage))

    def test_rappel_unique_et_annulation(self):
        rappels, annulations = [], []
        def planifier(delai,fonction):
            rappels.append((delai,fonction))
            return "rappel-1"
        objet = SimpleNamespace(en_cours=True,_id_after=None,interval_ms=100,
                                _mettre_a_jour=lambda:None,after=planifier,
                                after_cancel=annulations.append)
        classe=tableau.TableauDeBordTempsReel
        classe._planifier_mise_a_jour(objet)
        classe._planifier_mise_a_jour(objet)
        self.assertEqual(len(rappels),1)
        classe._annuler_mise_a_jour(objet)
        self.assertIsNone(objet._id_after)
        self.assertEqual(annulations,["rappel-1"])


@unittest.skipIf(serpent is None,"pygame non installé")
class TestSerpent(unittest.TestCase):
    def test_bord_traversant(self):
        self.assertEqual(serpent.avancer([(0,0)],"GAUCHE"),(serpent.COLONNES-1,0))

    def test_case_queue_liberee(self):
        corps=[(1,1),(1,2),(0,2),(0,1)]
        resultat=serpent.mettre_a_jour(corps,"GAUCHE",(5,5),0,random.Random(0))
        self.assertFalse(resultat[-1])
        self.assertEqual(resultat[0][0],(0,1))
        self.assertEqual(len(resultat[0]),4)

    def test_collision_corps(self):
        corps=[(1,1),(1,2),(0,2),(0,1)]
        copie=corps[:]
        self.assertTrue(serpent.mettre_a_jour(corps,"BAS",(5,5),0,random.Random(0))[-1])
        self.assertEqual(corps,copie)

    def test_grille_pleine(self):
        corps=[(x,y) for y in range(serpent.LIGNES) for x in range(serpent.COLONNES)]
        self.assertIsNone(serpent.placer_nourriture(corps,random.Random(0)))

    def test_demi_tour_refuse(self):
        demandee=serpent.choisir_direction("DROITE","DROITE",serpent.pygame.K_UP)
        self.assertEqual(demandee,"HAUT")
        self.assertEqual(serpent.choisir_direction("DROITE",demandee,serpent.pygame.K_LEFT),"HAUT")


class TestApprentissage(unittest.TestCase):
    def test_retards_et_decoupage(self):
        serie=temperatures.generer_serie_temperature()
        df=prevision.construire_variables_retard(serie)
        self.assertEqual(len(df),993)
        np.testing.assert_array_equal(df["temp_lag1"],serie["temperature_C"].iloc[6:-1])
        np.testing.assert_array_equal(df["temp_lag7"],serie["temperature_C"].iloc[:-7])
        apprentissage,test=prevision.split_train_test(df)
        self.assertEqual((len(apprentissage),len(test)),(794,199))
        self.assertLess(apprentissage["date"].max(),test["date"].min())

    def test_cible_test_constante(self):
        serie=temperatures.generer_serie_temperature()
        apprentissage,test=prevision.split_train_test(prevision.construire_variables_retard(serie))
        test["temperature_C"]=0.1
        with self.assertRaises(ValueError):
            prevision.entrainer_modeles(apprentissage,test)

    def test_calendrier_incomplet(self):
        serie=temperatures.generer_serie_temperature(n_jours=20).drop(index=4)
        with tempfile.TemporaryDirectory() as dossier:
            fichier=Path(dossier)/"serie.csv"
            serie.to_csv(fichier,index=False)
            with self.assertRaises(ValueError):
                prevision.charger_serie(str(fichier))

    def test_standardisation_sans_fuite(self):
        apprentissage=np.array([[1.,4.],[3.,4.],[5.,4.]])
        test=np.array([[100.,4.]])
        a,b,transformateur=classification.standardiser_donnees(apprentissage,test)
        np.testing.assert_allclose(transformateur.mean_,[3,4])
        np.testing.assert_allclose(a.mean(axis=0),[0,0],atol=1e-15)
        self.assertEqual(b[0,1],0)
        self.assertGreater(b[0,0],50)

    def test_cinq_voisins(self):
        with self.assertRaises(ValueError):
            classification.entrainer_et_evaluer_classifieurs(
                np.zeros((4,2)),np.array([0,1,0,1]),np.zeros((2,2)),np.array([0,1]))

    def test_negations_conservees(self):
        resultat=sentiment.nettoyer_texte("Ce modèle ne fonctionne pas, malgré l'effort.")
        self.assertIn("modèle",resultat)
        self.assertIn("ne",resultat.split())
        self.assertIn("pas",resultat.split())

    def test_corpus_identiques_refuses(self):
        with tempfile.TemporaryDirectory() as dossier:
            fichier=Path(dossier)/"corpus.csv"
            pd.DataFrame({"texte":["Clair !","clair","Mauvais","Confus"],
                          "sentiment":[1,1,0,0]}).to_csv(fichier,index=False)
            with self.assertRaises(ValueError):
                sentiment.charger_et_preparer_corpus(fichier)


if __name__ == "__main__":
    unittest.main()

