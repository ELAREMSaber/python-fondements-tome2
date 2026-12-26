# Projets de synthèse : chapitre 7

Ce dossier contient 31 fichiers Python : 26 programmes ou modules correspondant aux 26 listings du chapitre, et cinq compléments. Les données synthétiques des exemples peuvent être recréées localement par les scripts. Exécuter les commandes depuis ce dossier : les chemins relatifs et les fichiers produits sont définis par rapport au répertoire de travail courant.

Pour les projets 10 à 14, les listings du livre présentent la préparation des données, l'apprentissage et l'évaluation numérique. Les programmes complets comprennent également les fonctions de production des figures : séries et prévisions, matrices de confusion, coefficients associés aux termes, frontières de décision et images de chiffres manuscrits. Leurs paramètres de calcul et leurs données sont identiques à ceux des listings. Les matrices de confusion numériques sont affichées avant leur représentation graphique.

Les projets 1 à 3 conservent leurs fonctions de visualisation dans les listings, puisque la construction des graphiques fait partie de leurs objectifs. Les programmes des interfaces comprennent le code d'affichage nécessaire à leur fonctionnement.

## Environnement

Les exemples numériques ont été exécutés avec Python 3.12.14, NumPy 2.3.5, pandas 2.2.3, Matplotlib 3.10.8, SciPy 1.17.0 et scikit-learn 1.8.0. Les tests de la logique du jeu utilisent pygame 2.6.1. Le fichier requirements.txt fixe les versions de ces six bibliothèques. Pour un autre interpréteur, choisir des versions compatibles et consigner cet environnement séparément.

Sous Linux ou macOS, créer un environnement isolé, l'activer, puis installer les dépendances :

~~~sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
~~~

Dans PowerShell sous Windows, remplacer la commande d'activation par .venv\Scripts\Activate.ps1. Effectuer l'activation avant l'installation.

Les projets 7 et 8 exigent une installation fonctionnelle de Tk et un affichage graphique. La commande suivante vérifie que Tk ouvre une fenêtre :

~~~sh
python -m tkinter
~~~

Le projet 9 exige pygame, inclus dans requirements.txt, ainsi qu’un affichage graphique. Tk dépend de l’installation de Python et du système ; il n’est pas installé par ce fichier.

Les programmes complets sauvegardent leurs figures statiques. Le projet 3 utilise le CSV fourni. Dans cette version du script 7.5, les trois fonctions de tracé reçoivent le paramètre `nom_base` et enregistrent leurs figures sans ouvrir de fenêtre. Les autres projets concernés les affichent également. Fermer chaque fenêtre pour poursuivre le programme. Une exécution sans affichage peut utiliser le moteur Agg de Matplotlib ; cela ne permet pas d'exécuter les interfaces Tk ou le jeu.

## Ordre d'exécution

| Projet | Commandes à exécuter dans l'ordre |
|---|---|
| 1 : Analyse exploratoire | python t2_proj1_generate_data.py<br>python t2_proj1_eda_script.py |
| 2 : Séries multicapteurs | python t2_proj2_generate_data.py<br>python t2_proj2_analyse_multicapteurs.py |
| 3 : Tableau de bord | python t2_proj3_dashboard.py |
| 4 : Sudoku | python t2_proj4_sudoku_solver.py |
| 5 : Structures et planification | python t2_proj5_demo.py |
| 6 : Parcours de graphes | python t2_proj6_demo_transport.py |
| 7 : Bibliothèque scientifique | python t2_proj7_biblio_tkinter.py |
| 8 : Acquisition simulée | python t2_proj8_dashboard.py |
| 9 : Jeu du serpent | python t2_proj9_snake.py |
| 10 : Prévision temporelle | python t2_proj10_generate_series.py<br>python t2_proj10_time_series_regression.py |
| 11 : Classification tabulaire | python t2_proj11_generate_tabular.py<br>python t2_proj11_tabular_classif_solution.py |
| 12 : Analyse de sentiment | python t2_proj12_sentiment.py |
| 13 : Deux lunes | python t2_proj13_mlp_moons.py |
| 14 : Chiffres manuscrits | python t2_proj14_mlp_digits_solution.py |

Exécutez chaque commande sur une ligne distincte. Les modules structures_avancees.py et t2_proj6_graphes.py sont importés par les démonstrations ; les exécuter seuls ne produit pas de sortie.

## Inventaire et expériences complémentaires

Les fichiers Python complémentaires qui ne correspondent pas à un listing imprimé sont :

| Fichier | Rôle |
|---|---|
| generer_traction_acier.py | Recréer les données synthétiques utilisées par le projet 3. |
| t2_proj7_generate_biblio.py | Créer les trois références fictives de démonstration. |
| t2_proj13_multi_graines.py | Répéter la comparaison des deux lunes sur 30 réalisations et écrire resultats_deux_lunes.csv. |
| t2_proj14_courbe_apprentissage.py | Comparer les modèles selon l’effectif, sur le développement seul, avec trois plis stratifiés. |
| test_projets.py | Exécuter la suite de tests des invariants et des cas limites. |

Les expériences et contrôles suivants complètent l’exécution principale des projets. Cinq d’entre eux ont un listing dans le livre ; les programmes des 30 graines et de la courbe d’apprentissage sont fournis en complément.

| Projet | Commande | Données et résultat |
|---|---|---|
| 6 | python t2_proj6_test_differentiel.py | Compare Dijkstra à un oracle sur 500 graphes aléatoires. |
| 8 | python t2_proj8_gain_retard.py | Compare gains et retards théoriques et mesurés pour 5 et 15 points, sans interface. |
| 10 | python t2_proj10_multi_graines.py | Génère en mémoire 300 séries et compare les RMSE de la persistance, de la régression et du signal exact. |
| 11 | python t2_proj11_validation_croisee.py | Réutilise le CSV du projet 11 et compare trois modèles sur les mêmes 50 plis. |
| 12 | python t2_proj12_patrons.py | Reconstruit le corpus synthétique en mémoire et réserve successivement chacun de ses quatre patrons au test. |
| 13 | python t2_proj13_multi_graines.py | Compare les scores appariés sur 30 réalisations et remplace resultats_deux_lunes.csv. |
| 14 | python t2_proj14_courbe_apprentissage.py | Compare les deux modèles sur trois fractions des observations de développement. |

La validation croisée du projet 11 emploie les 500 observations, y compris celles du test de l’expérience précédente. Elle constitue une comparaison descriptive distincte ; elle ne fournit pas une nouvelle évaluation finale indépendante. La standardisation est réajustée à l’intérieur de chaque pli d’apprentissage. Les 50 scores de validation sont dépendants : leur écart type décrit leur dispersion et ne constitue pas une erreur type sur 50 observations indépendantes.

Le tableau de bord du projet 8 utilise par défaut une moyenne causale sur 5 points au pas de 0,1 s. Au démarrage, il moyenne les seules valeurs disponibles. L’historique du filtre reste indépendant du nombre de points affichés. Pour une sinusoïde de 0,5 Hz en régime établi, le gain vaut environ 0,904 et le retard 0,20 s ; le script de mesure compare aussi une fenêtre de 15 points. Les valeurs de bruit affichées par ce script proviennent du calcul théorique pour un bruit blanc indépendant.

## Données créées localement

- generer_traction_acier.py crée traction_acier.csv avec les 80 observations synthétiques du chapitre 3. Les colonnes sont temps_s, deformation et contrainte_MPa. Le temps est exprimé en secondes, la déformation est sans dimension et la contrainte est exprimée en MPa. Le modèle possède une pente de 210 000 MPa jusqu'à la déformation 0,0012, puis une pente de 10 000 MPa en déformation totale. Le bruit gaussien a un écart type de 5 MPa et le générateur utilise la graine 123. Ce fichier ne contient aucune mesure expérimentale.
- grille_sudoku.txt est fourni avec les neuf lignes reproduites dans le chapitre. Pour recréer ce fichier, renommer d’abord la copie existante, puis exécuter python t2_proj4_generate_grille.py. Le générateur reprend exactement le script imprimé et refuse de remplacer un fichier existant. Les chiffres déjà présents doivent être conservés par le solveur ; 0 représente une case vide.
- Pour créer les trois références fictives destinées à la démonstration de l'interface, exécuter python t2_proj7_generate_biblio.py ; il produit biblio_exemple.csv. Le programme principal utilise biblio_scientifique.csv, créé vide à son premier lancement. Les commandes de démonstration ci-dessous ouvrent le fichier d'exemple pour retrouver les captures du chapitre. Les ajouts restent en mémoire jusqu'à l'action « Sauvegarder ». La sauvegarde écrit un fichier temporaire avant remplacement et préserve les permissions du fichier existant.
- Les projets 1, 2, 10 et 11 disposent chacun d'un générateur autonome. Ces générateurs remplacent leur CSV de sortie. Les graphiques remplacent les fichiers portant le même nom.
- Dans le projet 1, mesure_1 est exprimée dans une unité de déplacement arbitraire u et mesure_2 en newtons. La seconde grandeur résulte d'une combinaison du déplacement bruité et de sa dérivée numérique ; les erreurs des deux grandeurs ne sont pas indépendantes.
- Le projet 12 crée sentiments_courts.csv seulement si ce fichier est absent. Il conserve un corpus existant et vérifie son contenu avant l'apprentissage. Pour régénérer le corpus de démonstration, déplacer le fichier existant avant d'exécuter le script.
- Les projets 13 et 14 ne nécessitent aucun fichier de données externe : make_moons génère les observations en mémoire et load_digits charge le jeu fourni avec scikit-learn.

Les générateurs de Sudoku et de bibliothèque ouvrent leur fichier en mode x : ils refusent d'écraser un fichier existant et signalent FileExistsError. Pour régénérer leur exemple, renommer d'abord le fichier existant. Le générateur de traction remplace son CSV de sortie.

Conserver les données originales dans un dossier distinct avant toute adaptation des générateurs. Les scripts pédagogiques n'organisent pas des sauvegardes successives des fichiers de sortie.

## Démonstration bibliographique

Pour afficher les trois références fictives du fichier fourni, lancez la commande suivante.

~~~sh
python -c "import t2_proj7_biblio_tkinter as m; m.CHEMIN_FICHIER='biblio_exemple.csv'; m.main()"
~~~

La fenêtre nécessite Tk et un affichage graphique. Une sauvegarde remplace le fichier ouvert. Si `biblio_exemple.csv` manque, exécutez au préalable `python t2_proj7_generate_biblio.py`.

## Vérification

~~~sh
python -m unittest -v test_projets
~~~

La suite comporte 36 tests. Elle crée sa grille de Sudoku dans un dossier temporaire à l'aide du générateur livré ; elle s'exécute sans fichier de données préfabriqué et ne modifie pas les fichiers d'une session.

Les tests portent sur les cas limites et les invariants : génération reproductible, valeurs manquantes, lissage, résolution et restauration du Sudoku, propriété du tas, parcours et distances, fichiers CSV et conservation de leurs permissions, rappels programmés, fenêtre de lissage par défaut et sorties de la simulation, retards temporels, standardisation et nettoyage des textes.

Les cinq tests du serpent exigent pygame ; ils sont ignorés lorsque ce module est absent. Ils vérifient la logique sans ouvrir de fenêtre. Les contrôles d'affichage, le redimensionnement et les interactions clavier ou souris exigent une session graphique.

La suite de tests exige également que le module tkinter soit installé, car elle importe les modules des projets 7 et 8. Ces contrôles n'ouvrent pas de fenêtre et peuvent s'exécuter sans affichage.

## Interprétation des résultats

Les valeurs affichées dépendent du jeu fourni, du découpage et des paramètres du script. Une graine fixe ne garantit pas l'identité numérique entre toutes les versions des bibliothèques.

La prévision du projet 10 utilise les observations passées réellement disponibles à chaque date : elle est effectuée à un pas, sans prévision récursive sur toute la période de test. Les projets d'apprentissage ajustent leurs transformations sur les seules observations d'apprentissage. Toute recherche d'hyperparamètres doit conserver un ensemble de test final distinct.

Le corpus de sentiment repose sur des patrons répétitifs. Le score de 100 % du découpage aléatoire initial ne mesure pas une capacité générale d'interprétation de textes indépendants. L'expérience réservant un patron entier au test obtient 0 % pour chacun des quatre patrons avec la configuration fournie ; ce résultat révèle les limites de ce corpus et de ce protocole, sans établir une incapacité générale de la méthode. Les chiffres manuscrits proviennent du jeu digits de scikit-learn, composé d'images 8 × 8 ; ce jeu est distinct de MNIST.


## Interface des graphes et courbe d'apprentissage

Le projet 6 utilise `parcours_largeur` et `parcours_profondeur`. La fonction
`dijkstra` renvoie `(distances, predecesseurs)`, comme au chapitre 2 ; la source
se désigne elle-même et un sommet inaccessible n'a pas de prédécesseur.

Exécuter `python t2_proj14_courbe_apprentissage.py` pour étudier l'effet de
l'effectif dans le projet 14. Le test de 360 observations reste réservé. Les
comparaisons portent sur trois plis des 1 437 observations de développement,
avec une standardisation réajustée dans chaque entraînement. Les écarts-types
entre plis décrivent une dispersion et ne sont pas des erreurs types.
