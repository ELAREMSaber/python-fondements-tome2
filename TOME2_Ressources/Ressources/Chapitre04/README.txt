INTRODUCTION À L'APPRENTISSAGE PROFOND : CHAPITRE 4

Les quinze scripts couvrent les exemples et les solutions du chapitre.
Le fichier 15 présente un réseau écrit avec NumPy.
Ils contiennent les calculs ainsi que les instructions complètes de tracé.
Les listings imprimés des solutions présentent les calculs, l'apprentissage
et l'évaluation ; les figures peuvent être reproduites avec ces scripts.
Exécuter les commandes depuis ce dossier : les fichiers CSV et les figures
sont lus ou écrits dans le répertoire de travail courant.

ENVIRONNEMENT

Les exemples ont été exécutés avec Python 3.12.14. Le fichier requirements.txt
fixe les versions de NumPy, pandas, Matplotlib et scikit-learn employées pour
les résultats imprimés.

Sous Linux ou macOS :

    python -m venv .venv
    source .venv/bin/activate
    python -m pip install -r requirements.txt

Dans PowerShell sous Windows, remplacer la commande d'activation par :

    .venv\Scripts\Activate.ps1

ACTIVITÉS ET ORDRE D'EXÉCUTION

Chaque script peut être lancé avec la commande python suivie de son nom.
Respecter les dépendances suivantes :

    python 05_generer_regression.py
    python 09_descente_gradient.py

    python 06_generer_perceptron.py
    python 10_donnees_perceptron.py
    python 11_entrainer_perceptron.py

    python 07_generer_deux_lunes.py
    python 12_comparer_classifieurs.py
    python 13_validation_regularisation.py

Le script 10 inspecte le fichier produit par 06 sans le remplacer. Le script 11
implémente la règle de correction du perceptron, compte les corrections et calcule
les bornes associées à la droite de contrôle et à la droite apprise ; il produit la figure de la droite apprise. Il utilise
les mêmes cent observations que l'énoncé, sans réserver de test de généralisation.

Les scripts 01_preparer_donnees.py, 02_perceptron.py,
03_reseau_multicouche.py, 04_frontiere_reseau.py, 08_neurone_sigmoide.py,
14_chiffres_manuscrits.py et 15_reseau_numpy.py sont autonomes. Le script 14
charge le jeu digits fourni avec scikit-learn, sans téléchargement.

Les nombres en tête des fichiers ne suivent pas toujours la numérotation du
livre. Le script 4.5 correspond à 15_reseau_numpy.py. Pour l’exercice 4.2,
le générateur du script 4.6 est livré sous le nom 05_generer_regression.py.

Les générateurs 05, 06 et 07 remplacent leur fichier CSV de sortie.
Le script 13 lit donnees_deux_lunes.csv : exécuter d'abord le script 07.
Il compare les mêmes six pénalités sur trente partitions appariées. Les
écarts types décrivent la dispersion entre partitions, pas un intervalle de
confiance sur une population. Le calcul comporte 180 entraînements de
validation, puis un entraînement final ; sa durée dépend de la machine.
Pour retrouver les résultats du chapitre, conserver les graines et le
fichier produit par le script 07.

AFFICHAGE ET RÉSULTATS

Fermer chaque fenêtre Matplotlib pour poursuivre l'exécution. Une exécution
sans affichage peut utiliser le moteur Agg. Les figures enregistrées par
les scripts remplacent les fichiers PDF portant le même nom ; conserver
séparément les résultats que l'on souhaite préserver.

Les données des régressions et des deux classes sont synthétiques. Les graines
fixées permettent de reproduire les tirages dans l'environnement indiqué ;
elles ne garantissent pas l'identité des résultats entre toutes les versions
des bibliothèques.

Les scores concernent les observations réservées par chaque script. Le
script 13 distingue explicitement les ensembles d'apprentissage, de
validation et de test final. Le réentraînement emploie un lot complet et
multiplie alpha par le rapport des effectifs, pour préserver le coefficient
de la pénalité dans la perte moyenne. Le test final intervient une seule fois. Un score obtenu sur ces jeux pédagogiques ne
constitue pas une mesure générale de performance sur d'autres données.

Le script 15 contrôle les 65 dérivées de son réseau par différences finies au
point d'initialisation, puis réalise 3000 mises à jour. Ce contrôle local ne
constitue pas une preuve de correction pour toutes les entrées possibles.
