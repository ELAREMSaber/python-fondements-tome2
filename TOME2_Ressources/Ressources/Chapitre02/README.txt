CHAPITRE 2 - STRUCTURES DE DONNÉES AVANCÉES

Ce dossier contient les 48 fichiers correspondant aux scripts 2.1 à 2.48 du livre.

UTILISATION

Depuis ce dossier, lancer un fichier avec Python, par exemple :
    python script_01_pile_file.py

Conserver les fichiers ensemble : les fonctions utilisées dans un autre script
sont importées explicitement depuis le fichier voisin. Aucun lancement préalable
n'est nécessaire. Importer un module ne lance pas sa démonstration.
Les fichiers limités à des définitions se terminent sans affichage.
Les versions utilisées pour la vérification figurent dans l'avant-propos et
dans le fichier d'environnement fourni avec les ressources.

Les scripts utilisent seulement la bibliothèque standard de Python.
Les durées des chronométrages varient avec la machine et sa charge.

CORRESPONDANCE AVEC LE LIVRE

Script 2.1 — Pile et file de priorité avec ordre d’arrivée
Fichier : script_01_pile_file.py
Page 75 · Cours
Imports locaux : aucun.

Script 2.2 — Tas binaire minimal implémenté sur une liste
Fichier : script_02_tas_minimal.py
Page 76 · Cours
Imports locaux : aucun.

Script 2.3 — Graphe orienté simple représenté par listes d’adjacence
Fichier : script_03_graphe_representation.py
Page 78 · Cours
Imports locaux : aucun.

Script 2.4 — Recherche, insertion et suppression dans un ABR
Fichier : script_04_abr_operations.py
Page 80 · Cours
Imports locaux : aucun.

Script 2.5 — Arbre binaire représenté par un dictionnaire
Fichier : script_05_arbre_exemple.py
Page 82 · Cours
Imports locaux : aucun.

Script 2.6 — Parcours en profondeur et en largeur d’un arbre
Fichier : script_06_dfs_bfs_arbre.py
Page 82 · Cours
Imports locaux : script_05_arbre_exemple.py : arbre_exemple.

Script 2.7 — Parcours préfixé, infixé et postfixé
Fichier : script_07_parcours_arbres_binaires.py
Page 83 · Cours
Imports locaux : script_05_arbre_exemple.py : arbre_exemple.

Script 2.8 — Dijkstra : distances et prédécesseurs
Fichier : script_08_dijkstra_python.py
Page 85 · Cours
Imports locaux : aucun.

Script 2.9 — Distances minimales depuis le sommet A
Fichier : script_09_dijkstra_affichage_distances.py
Page 86 · Cours
Imports locaux : script_08_dijkstra_python.py : dijkstra, graphe_dijkstra.

Script 2.10 — Reconstruction d’un chemin à partir des prédécesseurs
Fichier : script_10_dijkstra_avec_chemin.py
Page 87 · Cours
Imports locaux : script_08_dijkstra_python.py : dijkstra, graphe_dijkstra.

Script 2.11 — Calcul d’un indice et exemple de collision
Fichier : script_11_hachage_simple.py
Page 88 · Cours
Imports locaux : aucun.

Script 2.12 — Table à chaînage avec clés textuelles
Fichier : script_12_chainage_hachage.py
Page 89 · Cours
Imports locaux : aucun.

Script 2.13 — Sondage linéaire borné : insertion et recherche
Fichier : script_13_adressage_ouvert_lineaire.py
Page 90 · Cours
Imports locaux : aucun.

Script 2.14 — Extension de la table à sondage linéaire avec réhachage
Fichier : script_14_rehashage_automatique.py
Page 92 · Cours
Imports locaux : script_13_adressage_ouvert_lineaire.py : TableHachageAdressageOuvert.

Script 2.15 — Évaluation exacte d’une expression postfixée avec une pile
Fichier : script_15_evaluation_postfixe.py
Page 97 · Corrigé de l’exercice 2.1
Imports locaux : aucun.

Script 2.16 — Validation de trois familles de délimiteurs
Fichier : script_16_parentheses_pile.py
Page 98 · Corrigé de l’exercice 2.2
Imports locaux : aucun.

Script 2.17 — Validation par suppressions successives de paires
Fichier : script_17_parentheses_sans_pile.py
Page 98 · Corrigé de l’exercice 2.2
Imports locaux : script_16_parentheses_pile.py : tests.

Script 2.18 — Conversion binaire par divisions et dépilement
Fichier : script_18_decimal_vers_binaire_pile.py
Page 99 · Corrigé de l’exercice 2.3
Imports locaux : aucun.

Script 2.19 — Ordonnancement de patients fictifs à priorité fixée
Fichier : script_19_file_urgences_heap.py
Page 100 · Corrigé de l’exercice 2.4
Imports locaux : aucun.

Script 2.20 — Fusion de tas par insertions successives
Fichier : script_20_fusion_naive.py
Page 100 · Corrigé de l’exercice 2.5
Imports locaux : aucun.

Script 2.21 — Fusion de tas par construction linéaire
Fichier : script_21_fusion_heapify.py
Page 101 · Corrigé de l’exercice 2.5
Imports locaux : aucun.

Script 2.22 — Comparaison des ordres d’extraction après fusion
Fichier : script_22_fusion_demo.py
Page 101 · Corrigé de l’exercice 2.5
Imports locaux : script_20_fusion_naive.py : fusion_tas_insertions ; script_21_fusion_heapify.py : fusion_tas_construction.

Script 2.23 — Simulation et comparaison des sélections externes
Fichier : script_23_ascenseur_pile_heap.py
Page 102 · Corrigé de l’exercice 2.6
Imports locaux : aucun.

Script 2.24 — Nœud binaire commun aux exercices sur les ABR
Fichier : script_24_abr_noeud.py
Page 103 · Corrigé de l’exercice 2.7
Imports locaux : aucun.

Script 2.25 — Validation récursive d’un ABR par bornes strictes
Fichier : script_25_abr_validation_recursive.py
Page 104 · Corrigé de l’exercice 2.7
Imports locaux : aucun.

Script 2.26 — Validation itérative par parcours infixé
Fichier : script_26_abr_validation_iterative.py
Page 104 · Corrigé de l’exercice 2.7
Imports locaux : aucun.

Script 2.27 — Arbre vide, ABR valide, violation profonde et doublon
Fichier : script_27_abr_tests.py
Page 104 · Corrigé de l’exercice 2.7
Imports locaux : script_24_abr_noeud.py : Noeud ; script_25_abr_validation_recursive.py : est_abr_recursif ; script_26_abr_validation_iterative.py : est_abr_iteratif.

Script 2.28 — Plus court chemin par parcours en largeur
Fichier : script_28_bfs_plus_court_chemin.py
Page 105 · Corrigé de l’exercice 2.8
Imports locaux : aucun.

Script 2.29 — Chemins accessibles, composantes séparées et identifiant None
Fichier : script_29_bfs_exemples.py
Page 105 · Corrigé de l’exercice 2.8
Imports locaux : script_28_bfs_plus_court_chemin.py : plus_court_chemin_largeur.

Script 2.30 — Détection récursive par trois états d’exploration
Fichier : script_30_cycle_recursif.py
Page 106 · Corrigé de l’exercice 2.9
Imports locaux : aucun.

Script 2.31 — Détection itérative avec conservation de l’état des parcours
Fichier : script_31_cycle_iteratif.py
Page 106 · Corrigé de l’exercice 2.9
Imports locaux : aucun.

Script 2.32 — Cycles, convergence de branches et sommet terminal implicite
Fichier : script_32_cycle_tests.py
Page 107 · Corrigé de l’exercice 2.9
Imports locaux : script_30_cycle_recursif.py : a_cycle_recursif ; script_31_cycle_iteratif.py : a_cycle_iteratif.

Script 2.33 — Recherche récursive du plus proche ancêtre commun
Fichier : script_33_lca_recursif.py
Page 108 · Corrigé de l’exercice 2.10
Imports locaux : aucun.

Script 2.34 — Recherche itérative du plus proche ancêtre commun
Fichier : script_34_lca_iteratif.py
Page 108 · Corrigé de l’exercice 2.10
Imports locaux : aucun.

Script 2.35 — Ancêtre commun de deux nœuds, d’un ancêtre et d’un nœud identique
Fichier : script_35_lca_exemple.py
Page 108 · Corrigé de l’exercice 2.10
Imports locaux : script_24_abr_noeud.py : Noeud ; script_33_lca_recursif.py : ancetre_commun ; script_34_lca_iteratif.py : ancetre_commun_iteratif.

Script 2.36 — Graphe orienté avec consultation protégée et parcours
Fichier : script_36_graphe_oriente_dfs.py
Page 109 · Corrigé de l’exercice 2.11
Imports locaux : aucun.

Script 2.37 — Réseau fictif et vérification de l’indépendance d’une consultation
Fichier : script_37_graphe_oriente_exemple_utilisation.py
Page 109 · Corrigé de l’exercice 2.11
Imports locaux : script_36_graphe_oriente_dfs.py : GrapheOriente.

Script 2.38 — Tri topologique avec choix lexicographique parmi les tâches disponibles
Fichier : script_38_topo_kahn_heap.py
Page 110 · Corrigé de l’exercice 2.12
Imports locaux : aucun.

Script 2.39 — Planification de deux branches et vérification des contraintes
Fichier : script_39_tri_topologique_exemple.py
Page 111 · Corrigé de l’exercice 2.12
Imports locaux : script_38_topo_kahn_heap.py : tri_topologique_kahn.

Script 2.40 — Table à chaînage avec recherche, suppression et compteur
Fichier : script_40_table_hachage_chainage_facteur.py
Page 111 · Corrigé de l’exercice 2.13
Imports locaux : aucun.

Script 2.41 — Collisions forcées, mise à jour et valeur None
Fichier : script_41_table_hachage_tests.py
Page 112 · Corrigé de l’exercice 2.13
Imports locaux : script_40_table_hachage_chainage_facteur.py : TableHachageChainage.

Script 2.42 — Comparaison de chaînes par fréquences exactes
Fichier : script_42_anagrammes_hachage.py
Page 113 · Corrigé de l’exercice 2.14
Imports locaux : aucun.

Script 2.43 — Anagrammes, fréquences différentes et traitement exact des caractères
Fichier : script_43_anagrammes_exemples.py
Page 113 · Corrigé de l’exercice 2.14
Imports locaux : script_42_anagrammes_hachage.py : sont_anagrammes.

Script 2.44 — Table à chaînage extensible avec seuil effectivement respecté
Fichier : script_44_table_hachage_redimensionnement.py
Page 114 · Corrigé de l’exercice 2.15
Imports locaux : script_40_table_hachage_chainage_facteur.py : TableHachageChainage.

Script 2.45 — Vérifications du redimensionnement et comparaison répétée des durées
Fichier : script_45_table_hachage_redimensionnable_tests.py
Page 115 · Corrigé de l’exercice 2.15
Imports locaux : script_40_table_hachage_chainage_facteur.py : TableHachageChainage ; script_44_table_hachage_redimensionnement.py : TableHachageExtensible.

Script 2.46 — Premier caractère de fréquence un, sans relire la chaîne
Fichier : script_46_premier_non_repete.py
Page 116 · Corrigé de l’exercice 2.16
Imports locaux : aucun.

Script 2.47 — Caractère unique, absence et chaîne vide
Fichier : script_47_premier_non_repete_exemples.py
Page 116 · Corrigé de l’exercice 2.16
Imports locaux : script_46_premier_non_repete.py : premier_caractere_unique.

Script 2.48 — Index inversé avec règles de normalisation explicites et résultats indépendants
Fichier : script_48_index_inverse_robuste.py
Page 116 · Corrigé de l’exercice 2.17
Imports locaux : aucun.

