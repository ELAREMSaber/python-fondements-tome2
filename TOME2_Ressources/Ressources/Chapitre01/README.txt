CHAPITRE 1 - ALGORITHMES AVANCÉS

Ce dossier contient les 65 fichiers correspondant aux scripts 1.1 à 1.65 du livre.

UTILISATION

Depuis ce dossier, lancer un fichier avec Python, par exemple :
    python script_01_factorielle_recursive.py

Conserver les fichiers ensemble : les fonctions utilisées dans un autre script
sont importées explicitement depuis le fichier voisin. Aucun lancement préalable
n'est nécessaire. Importer un module ne lance pas sa démonstration.
Les fichiers limités à des définitions se terminent sans affichage.
Les versions utilisées pour la vérification figurent dans l'avant-propos et
dans le fichier d'environnement fourni avec les ressources.

NumPy est requis pour la comparaison des FFT et les exemples de Strassen.
Les autres scripts utilisent seulement la bibliothèque standard de Python.
Le script de récursion sans cas de base laisse volontairement son appel commenté.
Le schéma abstrait de retour sur trace exige les fonctions propres au problème.
Les durées des chronométrages varient avec la machine et sa charge.

CORRESPONDANCE AVEC LE LIVRE

Script 1.1 — Calcul récursif de la factorielle
Fichier : script_01_factorielle_recursive.py
Page 3 · Cours
Imports locaux : aucun.

Script 1.2 — Décompte récursif
Fichier : script_02_decompte_recursif.py
Page 3 · Cours
Imports locaux : aucun.

Script 1.3 — Visualisation de la pile récursive
Fichier : script_03_pile_recursive.py
Page 4 · Cours
Imports locaux : aucun.

Script 1.4 — Exemple volontairement incorrect : absence de cas de base
Fichier : script_04_recursion_sans_cas_de_base.py
Page 4 · Cours
Imports locaux : aucun.

Script 1.5 — Implémentation récursive naïve de la suite de Fibonacci
Fichier : script_05_fibonacci_naif.py
Page 5 · Cours
Imports locaux : aucun.

Script 1.6 — Calcul de la suite de Fibonacci avec mémoïsation
Fichier : script_06_fibonacci_memoisation.py
Page 5 · Cours
Imports locaux : aucun.

Script 1.7 — Factorielle récursive non terminale
Fichier : script_07_factorielle_non_terminale.py
Page 6 · Cours
Imports locaux : aucun.

Script 1.8 — Factorielle sous forme récursive terminale
Fichier : script_08_factorielle_terminale.py
Page 6 · Cours
Imports locaux : aucun.

Script 1.9 — Version itérative de la factorielle
Fichier : script_09_factorielle_iterative.py
Page 6 · Cours
Imports locaux : aucun.

Script 1.10 — Solution récursive des Tours de Hanoï
Fichier : script_10_tours_hanoi.py
Page 7 · Cours
Imports locaux : aucun.

Script 1.11 — Recherche binaire récursive par bornes inclusives
Fichier : script_11_recherche_binaire.py
Page 9 · Cours
Imports locaux : aucun.

Script 1.12 — Appel de la recherche binaire récursive
Fichier : script_12_recherche_binaire_exemple.py
Page 10 · Cours
Imports locaux : script_11_recherche_binaire.py : recherche_binaire_recursive.

Script 1.13 — Tri fusion stable modifiant la liste reçue
Fichier : script_13_tri_fusion.py
Page 10 · Cours
Imports locaux : aucun.

Script 1.14 — Utilisation du tri fusion
Fichier : script_14_tri_fusion_exemple.py
Page 11 · Cours
Imports locaux : script_13_tri_fusion.py : tri_fusion.

Script 1.15 — Tri rapide (version fonctionnelle pour la lisibilité)
Fichier : script_15_tri_rapide.py
Page 12 · Cours
Imports locaux : aucun.

Script 1.16 — Algorithme Quickselect en Python
Fichier : script_16_quickselect.py
Page 13 · Cours
Imports locaux : aucun.

Script 1.17 — Implémentation simple de la multiplication de Karatsuba en Python
Fichier : script_17_karatsuba_entiers.py
Page 15 · Cours
Imports locaux : aucun.

Script 1.18 — Implémentation pédagogique de la FFT (Cooley–Tukey) en Python
Fichier : script_18_fft.py
Page 16 · Cours
Imports locaux : aucun.

Script 1.19 — Comparaison répétée des FFT et mesure de leur écart numérique
Fichier : script_19_comparaison_fft.py
Page 17 · Cours
Imports locaux : script_18_fft.py : fft.

Script 1.20 — Implémentation pédagogique de l’algorithme de Strassen en Python
Fichier : script_20_strassen.py
Page 19 · Cours
Imports locaux : aucun.

Script 1.21 — Comparaison répétée de Strassen et du produit matriciel NumPy
Fichier : script_21_comparaison_strassen.py
Page 20 · Cours
Imports locaux : script_20_strassen.py : strassen.

Script 1.22 — Exemple de mémoïsation pour la suite de Fibonacci
Fichier : script_22_fibonacci_lru_cache.py
Page 21 · Cours
Imports locaux : aucun.

Script 1.23 — Nombre de chemins dans une grille par tabulation
Fichier : script_23_chemins_grille.py
Page 22 · Cours
Imports locaux : aucun.

Script 1.24 — Nombre de chemins avec mémoire réduite
Fichier : script_24_chemins_grille_memoire_reduite.py
Page 22 · Cours
Imports locaux : aucun.

Script 1.25 — Solution par tabulation du problème du sac à dos
Fichier : script_25_sac_a_dos.py
Page 23 · Cours
Imports locaux : aucun.

Script 1.26 — Algorithme glouton pour le rendu de monnaie
Fichier : script_26_rendu_monnaie_glouton.py
Page 24 · Cours
Imports locaux : aucun.

Script 1.27 — Vérification finie de la canonicité de l’euro
Fichier : script_27_euro_canonique.py
Page 25 · Cours
Imports locaux : script_26_rendu_monnaie_glouton.py : rendu_monnaie.

Script 1.28 — Sélection gloutonne d’activités par date de fin
Fichier : script_28_selection_activites.py
Page 26 · Cours
Imports locaux : aucun.

Script 1.29 — Utilisation d’une file de priorité avec heapq
Fichier : script_29_file_priorite.py
Page 27 · Cours
Imports locaux : aucun.

Script 1.30 — Schéma abstrait de retour sur trace à adapter au problème
Fichier : script_30_schema_retour_sur_trace.py
Page 28 · Cours
Imports locaux : aucun.

Script 1.31 — Recherche d’une somme cible par retour sur trace
Fichier : script_31_somme_cible.py
Page 28 · Cours
Imports locaux : aucun.

Script 1.32 — Résolution du problème des n reines par retour sur trace
Fichier : script_32_reines.py
Page 29 · Cours
Imports locaux : aucun.

Script 1.33 — Calcul récursif de la factorielle
Fichier : script_33_solution_factorielle_recursive.py
Page 36 · Corrigé de l’exercice 1.1
Imports locaux : aucun.

Script 1.34 — Calcul itératif de la factorielle
Fichier : script_34_solution_factorielle_iterative.py
Page 36 · Corrigé de l’exercice 1.1
Imports locaux : aucun.

Script 1.35 — Comparaison des factorielles récursive et itérative
Fichier : script_35_comparaison_factorielles.py
Page 36 · Corrigé de l’exercice 1.1
Imports locaux : script_33_solution_factorielle_recursive.py : factorielle_recursive ; script_34_solution_factorielle_iterative.py : factorielle_iterative.

Script 1.36 — Calcul récursif naïf de Fibonacci
Fichier : script_36_solution_fibonacci_naif.py
Page 37 · Corrigé de l’exercice 1.2
Imports locaux : aucun.

Script 1.37 — Réutilisation de la mémoïsation avec un cache partagé
Fichier : script_37_solution_fibonacci_memoisation.py
Imports locaux : script_06_fibonacci_memoisation.py : fibonacci_memo.
Page 37 · Corrigé de l’exercice 1.2

Script 1.38 — Mesure de Fibonacci naïf et mémoïsé avec un cache initialement vide
Fichier : script_38_comparaison_fibonacci.py
Page 37 · Corrigé de l’exercice 1.2
Imports locaux : script_36_solution_fibonacci_naif.py : fibonacci_naif ; script_37_solution_fibonacci_memoisation.py : fibonacci_memo.

Script 1.39 — Vérification récursive de palindrome avec normalisation
Fichier : script_39_palindrome_normalise.py
Page 38 · Corrigé de l’exercice 1.3
Imports locaux : aucun.

Script 1.40 — Test récursif de palindrome sans copie des sous-chaînes
Fichier : script_40_palindrome_indices.py
Page 39 · Corrigé de l’exercice 1.3
Imports locaux : aucun.

Script 1.41 — Algorithme d’Euclide récursif pour le PGCD
Fichier : script_41_pgcd_euclide.py
Page 39 · Corrigé de l’exercice 1.4
Imports locaux : aucun.

Script 1.42 — Comptage récursif d’occurrences dans une liste imbriquée
Fichier : script_42_occurrences_liste_imbriquee.py
Page 40 · Corrigé de l’exercice 1.5
Imports locaux : aucun.

Script 1.43 — Somme récursive des salaires dans un organigramme
Fichier : script_43_salaires_hierarchie.py
Page 41 · Corrigé de l’exercice 1.6
Imports locaux : aucun.

Script 1.44 — Tri fusion avec traces de division et de fusion
Fichier : script_44_tri_fusion_etapes.py
Page 42 · Corrigé de l’exercice 1.7
Imports locaux : aucun.

Script 1.45 — Élément majoritaire par division et conquête
Fichier : script_45_majoritaire_division.py
Page 43 · Corrigé de l’exercice 1.8
Imports locaux : aucun.

Script 1.46 — Élément majoritaire par comptage direct
Fichier : script_46_majoritaire_comptage.py
Page 44 · Corrigé de l’exercice 1.8
Imports locaux : aucun.

Script 1.47 — Élément majoritaire par l’algorithme de Boyer-Moore
Fichier : script_47_majorite_boyer_moore.py
Page 44 · Corrigé de l’exercice 1.8
Imports locaux : aucun.

Script 1.48 — Multiplication de grands entiers par Karatsuba et méthode classique
Fichier : script_48_karatsuba_chaines.py
Page 45 · Corrigé de l’exercice 1.9
Imports locaux : aucun.

Script 1.49 — Plages de dépassement : décomposition récursive et parcours linéaire
Fichier : script_49_plages_depassement.py
Page 48 · Corrigé de l’exercice 1.10
Imports locaux : aucun.

Script 1.50 — Rendu de monnaie par programmation dynamique ascendante
Fichier : script_50_rendu_monnaie_optimal.py
Page 50 · Corrigé de l’exercice 1.11
Imports locaux : aucun.

Script 1.51 — Sous-séquence croissante : longueurs et reconstruction
Fichier : script_51_sous_sequence_croissante.py
Page 51 · Corrigé de l’exercice 1.12
Imports locaux : aucun.

Script 1.52 — Longueur optimale par recherche dichotomique des fins minimales
Fichier : script_52_sous_sequence_croissante_longueur.py
Page 52 · Corrigé de l’exercice 1.12
Imports locaux : aucun.

Script 1.53 — Distance de Levenshtein par programmation dynamique
Fichier : script_53_levenshtein.py
Page 53 · Corrigé de l’exercice 1.13
Imports locaux : aucun.

Script 1.54 — Découpe de tige par mémoïsation
Fichier : script_54_decoupe_tige_memoisation.py
Page 56 · Corrigé de l’exercice 1.14
Imports locaux : aucun.

Script 1.55 — Découpe de tige par tabulation
Fichier : script_55_decoupe_tige_tabulation.py
Page 57 · Corrigé de l’exercice 1.14
Imports locaux : aucun.

Script 1.56 — Chemin de coût minimal et reconstruction par prédécesseurs
Fichier : script_56_chemin_cout_minimal.py
Page 58 · Corrigé de l’exercice 1.15
Imports locaux : aucun.

Script 1.57 — Coût minimal en conservant une seule ligne
Fichier : script_57_chemin_cout_minimal_memoire_reduite.py
Page 60 · Corrigé de l’exercice 1.15
Imports locaux : aucun.

Script 1.58 — Rendu glouton et rendu optimal par programmation dynamique
Fichier : script_58_comparaison_rendus_monnaie.py
Page 61 · Corrigé de l’exercice 1.16
Imports locaux : script_50_rendu_monnaie_optimal.py : rendu_optimal.

Script 1.59 — Allocation gloutonne fractionnaire par rapport gain/budget
Fichier : script_59_allocation_fractionnaire.py
Page 62 · Corrigé de l’exercice 1.17
Imports locaux : aucun.

Script 1.60 — Filtrage par fréquence avec perte irréversible de caractères
Fichier : script_60_filtrage_caracteres_frequents.py
Page 64 · Corrigé de l’exercice 1.18
Imports locaux : aucun.

Script 1.61 — Couverture gloutonne de points par intervalles de longueur λ
Fichier : script_61_couverture_points.py
Page 65 · Corrigé de l’exercice 1.19
Imports locaux : aucun.

Script 1.62 — Génération de permutations par retour sur trace
Fichier : script_62_permutations.py
Page 66 · Corrigé de l’exercice 1.20
Imports locaux : aucun.

Script 1.63 — Combinaisons atteignant une somme cible
Fichier : script_63_combinaisons_somme_cible.py
Page 67 · Corrigé de l’exercice 1.21
Imports locaux : aucun.

Script 1.64 — Vérification des placements et décompte à symétrie près
Fichier : script_64_reines_symetries.py
Page 68 · Corrigé de l’exercice 1.22
Imports locaux : script_32_reines.py : resoudre_n_reines.

Script 1.65 — Recherche d’un chemin dans un labyrinthe par retour sur trace
Fichier : script_65_labyrinthe.py
Page 69 · Corrigé de l’exercice 1.23
Imports locaux : aucun.

