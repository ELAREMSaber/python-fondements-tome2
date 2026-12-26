PYTHON : FONDEMENTS, TECHNIQUES ET APPLICATIONS
TOME 2 - MISE EN ŒUVRE AVANCÉE
CHAPITRE 7 - PROJETS DE SYNTHÈSE

Ce dossier contient 31 fichiers Python : 26 programmes ou modules
correspondant aux 26 listings des quatorze projets, et cinq compléments :
generer_traction_acier.py, t2_proj7_generate_biblio.py,
t2_proj13_multi_graines.py, t2_proj14_courbe_apprentissage.py et test_projets.py.

1. ENVIRONNEMENT

Environnement numérique vérifié : Python 3.12.14, NumPy 2.3.5,
pandas 2.2.3, Matplotlib 3.10.8, SciPy 1.17.0 et scikit-learn 1.8.0.
Les tests de la logique du projet 9 utilisent pygame 2.6.1.
Le fichier requirements.txt fixe les versions de ces six bibliothèques.
Les versions de NumPy et de scikit-learn indiquées ici exigent au moins
Python 3.11. La disponibilité de la syntaxe des scripts dès Python 3.10
ne signifie pas que ces versions de bibliothèques s'installent sur 3.10.

Depuis le dossier Chapitre07, dans un terminal Linux ou macOS :

    python3.12 -m venv .venv
    source .venv/bin/activate
    python -m pip install -r requirements.txt

Employer ensuite ce même interpréteur pour toutes les commandes ci-dessous.
Si un environnement compatible existe déjà, l'activer et y installer les
dépendances. La création d'un environnement n'est pas un préalable à chaque
lancement. L'installation des bibliothèques peut nécessiter Internet ; les
programmes ne téléchargent pas leurs jeux de données.

Le projet 9 et ses cinq tests exigent pygame, inclus dans requirements.txt.
L’application complète exige en outre un affichage graphique.

Les projets 7 et 8 exigent tkinter, Tk et un affichage graphique.
Vérifier leur disponibilité avec :

    python -m tkinter

Cette commande doit ouvrir une petite fenêtre de démonstration, à fermer
avant de poursuivre. Tk dépend de l'installation de Python et du système ;
il ne s'installe pas avec le fichier requirements.txt. La suite de tests
importe également tkinter, même si elle n'ouvre aucune fenêtre.

2. RÉPERTOIRE DE TRAVAIL ET FICHIERS PRODUITS

Lancer toutes les commandes depuis ce dossier Chapitre07. Conserver ensemble
les scripts et les modules : certains programmes importent d'autres fichiers
du dossier. Les chemins de données et de figures sont relatifs au répertoire
de travail courant.

Les figures PNG et les rapports texte homonymes sont remplacés à chaque
exécution. Les générateurs des projets 1, 2, 3, 10 et 11 remplacent aussi leur
CSV de sortie. Conserver les données personnelles dans un autre dossier.
Les générateurs du Sudoku et de la bibliothèque fictive refusent d'écraser
un fichier existant. Le projet 12 réutilise son corpus lorsqu'il existe.

Les programmes de tracé enregistrent leurs figures puis peuvent ouvrir des
fenêtres Matplotlib. Fermer chaque fenêtre pour permettre la suite du script.
Le projet 3 enregistre ses figures sans les afficher. Pour exécuter les
programmes numériques sans affichage sous Linux ou macOS, préfixer une
commande par MPLBACKEND=Agg ; cette option ne remplace pas l'affichage
nécessaire aux interfaces Tk et au jeu.

3. ORDRE D'EXÉCUTION DES PROJETS

Projet 1 - Analyse exploratoire

    python t2_proj1_generate_data.py
    python t2_proj1_eda_script.py

Données : mesures_scientifiques.csv.
Sorties : statistiques en console, t2_proj1_histogrammes.png,
t2_proj1_series_temps.png et t2_proj1_correlation.png.
Le nettoyage retire les lignes incomplètes, pas les points aberrants.

Projet 2 - Séries multicapteurs

    python t2_proj2_generate_data.py
    python t2_proj2_analyse_multicapteurs.py

Données : mesures_multicapteurs.csv.
Sorties : statistiques en console, t2_proj2_signaux_bruts.png,
t2_proj2_capteur1_smooth.png et t2_proj2_multicapteurs_smooth.png.
La moyenne glissante est centrée et ne convient pas à un traitement causal.

Projet 3 - Tableau de bord scientifique

    python t2_proj3_dashboard.py

Le fichier traction_acier.csv est déjà fourni. Pour le régénérer avec les
mêmes paramètres, exécuter d'abord :

    python generer_traction_acier.py

Cette commande remplace le CSV. Ses colonnes sont temps_s, deformation
et contrainte_MPa ; le fichier contient 80 observations synthétiques,
aucune mesure expérimentale. Le tableau de bord produit
traction_acier_histogrammes.png, traction_acier_series_temps.png,
traction_acier_nuages_points.png et traction_acier_rapport.txt.
Dans cette version du script 7.5, les trois fonctions de tracé reçoivent
le paramètre nom_base et enregistrent les figures sans ouvrir de fenêtre.
Compléter les commentaires du rapport à partir des résultats.

Projet 4 - Solveur de Sudoku

    python t2_proj4_sudoku_solver.py

Le fichier grille_sudoku.txt est déjà fourni. Après avoir renommé ce fichier,
on peut recréer l'exemple avec :

    python t2_proj4_generate_grille.py

Le générateur refuse un fichier homonyme existant. Le solveur affiche la
grille initiale et une solution ; il ne démontre pas son unicité.

Projet 5 - Structures de données et planification

    python t2_proj5_demo.py

Conserver structures_avancees.py dans le dossier. La démonstration affiche
les successeurs de A et l'ordre d'exécution des cinq tâches. Aucun fichier
de données n'est nécessaire.

Projet 6 - Parcours et distances dans un graphe

    python t2_proj6_demo_transport.py

Conserver t2_proj6_graphes.py et structures_avancees.py dans le dossier.
La console affiche les parcours BFS et DFS, puis les distances minimales.
Cette démonstration ne produit pas le dessin du réseau figurant dans le livre.
Pour comparer Dijkstra à un oracle sur 500 graphes aléatoires :

    python t2_proj6_test_differentiel.py

Projet 7 - Bibliothèque scientifique

    python t2_proj7_biblio_tkinter.py

L'application utilise biblio_scientifique.csv et crée un catalogue vide
si ce fichier n'existe pas. « Ajouter » modifie la liste en mémoire ;
« Sauvegarder » écrit d’abord un fichier temporaire, puis remplace le fichier
existant en conservant ses permissions. Quitter sans sauvegarder perd les ajouts.
Le filtre agit sur les titres, les auteurs et les mots-clés.

Le fichier biblio_exemple.csv contient les trois références fictives des
figures. Pour ouvrir ces données de démonstration, utiliser :

    python -c "import t2_proj7_biblio_tkinter as p; p.CHEMIN_FICHIER='biblio_exemple.csv'; p.main()"

Une sauvegarde depuis cette fenêtre modifie biblio_exemple.csv. Pour recréer
la démonstration, renommer d'abord ce fichier, puis exécuter :

    python t2_proj7_generate_biblio.py

Le générateur refuse d'écraser un fichier existant. L'application n'enregistre
pas automatiquement de capture d'écran.

Projet 8 - Acquisition simulée

    python t2_proj8_dashboard.py

Utiliser les boutons Démarrer, Arrêter et Réinitialiser, puis fermer la fenêtre.
Le temps affiché est simulé ; le rafraîchissement ne garantit pas une échéance
exacte. Le programme affiche le signal et des valeurs périodiques en console ;
il ne sauvegarde pas automatiquement de données ou de captures.
La moyenne glissante causale utilise 5 points par défaut, au pas de 0,1 s.
Au démarrage, elle moyenne les seules valeurs disponibles. L’historique du
filtre est indépendant du nombre de points affichés. Pour comparer le gain
et le retard de filtres de 5 et 15 points sur une sinusoïde de 0,5 Hz :

    python t2_proj8_gain_retard.py

Ce contrôle fonctionne sans interface. Pour 5 points, le gain est environ
0,904 et le retard 0,20 s en régime établi. L’écart type du bruit affiché
est calculé théoriquement pour un bruit blanc indépendant.

Projet 9 - Jeu du serpent

    python t2_proj9_snake.py

Pygame et un affichage graphique sont nécessaires. Diriger le serpent avec
les flèches ou les touches AZERTY/QWERTY indiquées dans le chapitre.
Après une fin de partie : R pour recommencer ; Échap pour quitter.
Les bords sont traversants. Aucun fichier de données n'est nécessaire.
Le jeu n'enregistre pas automatiquement de capture d'écran.

Projet 10 - Prévision temporelle à un pas

    python t2_proj10_generate_series.py
    python t2_proj10_time_series_regression.py

Données : serie_temperature_synthetique.csv.
Sorties : RMSE et R² en console, t2_proj10_serie_complete.png et
t2_proj10_predictions_test.png. Les observations des jours précédents sont
disponibles pendant le test ; il ne s'agit pas d'une prévision récursive
sur toute la période sans nouvelles observations.
Pour comparer les RMSE sur 300 séries générées en mémoire :

    python t2_proj10_multi_graines.py

Ce contrôle inclut le signal exact du générateur comme référence de calcul ;
celui-ci ne serait pas disponible dans un problème de prévision réel.

Projet 11 - Classification tabulaire

    python t2_proj11_generate_tabular.py
    python t2_proj11_tabular_classif_solution.py

Données : donnees_tabulaires_synthetiques.csv.
Sorties : métriques et matrices de confusion en console, figures dont les
noms commencent par t2_proj11_confusion_. La figure de régression logistique
est aussi enregistrée sous t2_proj11_confusion_logreg.png.
Pour la validation croisée appariée à 5 plis et 10 répétitions :

    python t2_proj11_validation_croisee.py

Les trois modèles utilisent les mêmes 50 plis. La standardisation est
ajustée dans chaque pli d’apprentissage. Cette comparaison descriptive
emploie les 500 observations, y compris le test de l’expérience précédente :
elle ne fournit pas de nouvelle évaluation finale indépendante. Les scores
des plis sont dépendants ; leur écart type ne constitue pas une erreur type
calculée à partir de 50 observations indépendantes.

Projet 12 - Sentiment et effets de gabarit

    python t2_proj12_sentiment.py

Le programme crée sentiments_courts.csv seulement s'il est absent.
Il réutilise et vérifie un corpus déjà présent. Pour retrouver le corpus
synthétique initial, renommer le CSV avant de relancer le programme.
Sorties : rapport de classification, t2_proj12_confusion.png et
t2_proj12_mots_influents.png. Le score sur ce petit corpus répétitif ne
mesure pas une performance générale sur des textes réels.
Pour réserver successivement un patron de phrases entier au test :

    python t2_proj12_patrons.py

Ce programme reconstruit les 48 phrases synthétiques en mémoire dans l’ordre
prévu par construire_donnees ; il n’utilise pas un éventuel CSV personnalisé.
Le découpage aléatoire initial donne 100 % avec la configuration fournie ;
les quatre tests sur un patron inédit donnent chacun 0 %. Ce constat décrit
les limites de ce corpus et de ce protocole, sans établir une incapacité
générale de la méthode.

Projet 13 - Classification de deux lunes

    python t2_proj13_mlp_moons.py

Les données sont générées en mémoire. Sorties : exactitudes en console,
t2_proj13_frontiere_logreg.png et t2_proj13_frontiere_mlp.png.
Les scores portent sur le test ; les figures montrent l'ensemble des points.
Pour répéter la comparaison sur 30 réalisations indépendantes du générateur :

    python t2_proj13_multi_graines.py

Ce programme complémentaire affiche les scores appariés, la moyenne de
leur différence, son erreur type et les avertissements de convergence.
Il remplace resultats_deux_lunes.csv, dont une copie est fournie. Dans chaque
réalisation, les deux modèles partagent le même découpage ; la graine agit
sur les données, le découpage et l’initialisation du réseau.

Projet 14 - Chiffres manuscrits

    python t2_proj14_mlp_digits_solution.py

Le jeu digits est fourni avec scikit-learn : aucun téléchargement du jeu
MNIST n'est effectué. Sorties : rapports de classification en console,
t2_proj14_digits_exemples.png, t2_proj14_digits_confusion.png et
t2_proj14_digits_erreurs.png.

Extension du projet 14 :

    python t2_proj14_courbe_apprentissage.py

Les 360 observations de test sont réservées. La courbe est calculée uniquement
sur les 1 437 observations de développement, avec trois plis stratifiés et
trois fractions d'apprentissage. Les deux modèles partagent les mêmes sous-ensembles.
Les écarts-types affichés décrivent la dispersion entre plis ; ce ne sont pas
des erreurs types. Aucun fichier n'est écrit et aucune fenêtre n'est ouverte.

Interface des graphes du projet 6 :
Les parcours sont nommés parcours_largeur et parcours_profondeur, comme au
chapitre 2. dijkstra renvoie (distances, predecesseurs), avec la source comme
son propre prédécesseur ; les sommets inaccessibles sont absents des
prédécesseurs et leur distance vaut l'infini.

4. VÉRIFICATIONS

Depuis le dossier Chapitre07 :

    python -m unittest -v test_projets

La suite contient 36 tests. Si pygame est absent, les cinq tests du serpent
sont signalés comme ignorés ; une telle exécution ne valide donc pas ce jeu.
Les tests contrôlent des fonctions et certains rappels sans ouvrir de fenêtre.
Ils vérifient notamment la fenêtre de 5 points par défaut, les sorties
actualisées de la simulation et la conservation des permissions d’un CSV
existant après sauvegarde. Ils ne constituent pas une vérification complète
des interactions graphiques.

Contrôles manuels complémentaires :
- Projet 7 : ajouter une référence, filtrer, sauvegarder, fermer et rouvrir.
- Projet 8 : démarrer, mettre en pause, reprendre, réinitialiser et fermer ;
  vérifier que la reprise ne multiplie pas les rappels.
- Projet 9 : vérifier les bords traversants, la croissance, les collisions,
  le refus d'un demi-tour, le redémarrage et la fermeture.

Les graines fixées facilitent la reproduction des expériences numériques,
mais ne garantissent pas des résultats identiques entre toutes les versions
de bibliothèques, configurations de calcul et plateformes. Conserver les
paramètres, les versions et les résultats lors d'une modification du projet.
