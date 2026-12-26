PROJET D'ITINÉRAIRES — CHAPITRE 6

Objectif
Rechercher un chemin de durée minimale dans un petit réseau orienté.
Les durées sont entières, positives ou nulles, exprimées en minutes.
Le modèle suppose des durées fixes et additives ; il ne représente ni
horaires, ni attente, ni tarifs, ni conditions de circulation.

Prérequis
Les fonctionnalités utilisées sont disponibles à partir de Python 3.10.
La console et les vérifications utilisent uniquement la bibliothèque standard.
L'interface graphique exige tkinter et un affichage graphique.
Employer une version de Python maintenue ; les vérifications de cette édition
ont été exécutées avec Python 3.12.

Lancement
Depuis ce dossier projet_itineraires, exécuter dans cet ordre :
1. python generer_donnees.py
2. python main.py A F
3. python -m tests.verifier
4. python interface.py
Selon l'installation, remplacer python par python3 dans toutes les commandes.
Le générateur crée donnees/reseau.json et refuse d'écraser un fichier existant.
Pour régénérer les données, renommer d'abord ce fichier.
Les vérifications ne modifient pas les données de l'application.
Les options -O et -OO sont refusées par les modules de vérification.

Console
python main.py             recherche A -> F
python main.py A G         annonce l'absence d'itinéraire
python main.py G G         renvoie G, de durée nulle
python main.py A Z         refuse la station inconnue
python main.py --help      affiche l'aide
Un résultat, même absent, produit le code de sortie 0. Une erreur de fichier
ou de demande produit le code 1 ; un nombre incorrect d'arguments, le code 2.

Format JSON
L'objet principal contient exactement les clés stations et liaisons.
stations est une liste non vide de noms uniques : chaînes non vides, sans
espaces aux extrémités, sensibles à la casse. liaisons est une liste de triplets
[depart, arrivee, duree]. Les deux stations doivent être déclarées. Les durées
sont des entiers Python positifs ou nuls, hors booléens. Les flottants, même
entiers comme 5.0, sont refusés. Les liaisons répétées et les clés JSON répétées
sont refusées. Les boucles et les stations isolées sont autorisées.
Le lecteur attend un fichier UTF-8. Une erreur de contenu lève ValueError ;
une erreur d'accès au fichier relève d'OSError.

Résultat de recherche
chercher_itineraire renvoie (chemin, duree), ou None si l'arrivée est inaccessible.
Une station inconnue provoque ValueError. Plusieurs chemins optimaux peuvent
exister : aucun départage par nombre de stations n'est garanti.
Le calcul ne modifie pas le réseau. Celui-ci doit rester valide et inchangé
entre sa construction et son utilisation.

Solutions
Les modules du dossier solutions mettent en œuvre les solutions programmées
des exercices 2, 3, 5 et 6. Pour les exécuter et les vérifier :
python -m solutions.verifier
Les exercices 1 et 4 portent sur l'organisation et l'état de l'interface ;
leurs solutions sont développées dans le chapitre.

Contrôle de la fenêtre
Rechercher A -> F ; choisir ensuite G comme arrivée et vérifier l'effacement
du résultat précédent. Calculer A -> G, puis G -> G. Fermer la fenêtre.
Le calcul s'exécute dans le fil de l'interface : ce choix convient aux petits
réseaux et doit être réévalué si le temps de réponse devient perceptible.
