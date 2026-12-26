# Python · Fondements, techniques et applications

**Tome 2 — Mise en œuvre avancée**  
Saber EL AREM · Eternal Wisdom Press

[Retrouver un script ou un exercice](TOME2_Ressources/SOMMAIRE.md) · [Lire le guide de démarrage](TOME2_Ressources/Ressources/LIRE_MOI.txt) · [Consulter les dépendances](TOME2_Ressources/requirements.txt)

Pour étudier un exemple, téléchargez le dépôt complet et décompressez-le. Ouvrez ensuite **`TOME2_Ressources/INDEX_RESSOURCES.html`** dans votre navigateur. L’index fonctionne hors ligne. Il donne la page, les fichiers et les commandes à exécuter. Sur GitHub, la [table de correspondance](TOME2_Ressources/SOMMAIRE.md) mène directement au code.

Un numéro de script et un numéro d’exercice peuvent désigner deux activités différentes. Par exemple, cherchez **3.18** pour ouvrir la première jointure contrôlée. Cherchez **exercice 3.10** pour retrouver la démarche d’analyse du mini-projet. Les préfixes des fichiers ne suivent pas toujours la numérotation imprimée.

## Parcourir le tome

| Chapitre | Repères du livre | Fichiers Python | Guide |
|:--|--:|--:|:--|
| 1 · [Algorithmes avancés](TOME2_Ressources/SOMMAIRE.md#chapitre-1) | 65 | 65 | [Imports et exemples](TOME2_Ressources/Ressources/Chapitre01/README.txt) |
| 2 · [Structures de données avancées](TOME2_Ressources/SOMMAIRE.md#chapitre-2) | 48 | 48 | [Modules et applications](TOME2_Ressources/Ressources/Chapitre02/README.txt) |
| 3 · [Données et analyses](TOME2_Ressources/SOMMAIRE.md#chapitre-3) | 46 | 47 | [Préparation des CSV](TOME2_Ressources/Ressources/Chapitre03/LIRE_MOI.md) |
| 4 · [Réseaux de neurones et apprentissage](TOME2_Ressources/SOMMAIRE.md#chapitre-4) | 15 | 15 | [Ordre des expériences](TOME2_Ressources/Ressources/Chapitre04/README.txt) |
| 5 · [Interfaces graphiques avec tkinter](TOME2_Ressources/SOMMAIRE.md#chapitre-5) | 32 | 34 | [Fenêtres et événements](TOME2_Ressources/Ressources/Chapitre05/LIRE_MOI.txt) |
| 6 · [Conception et organisation d’un projet Python](TOME2_Ressources/SOMMAIRE.md#chapitre-6) | 24 | 15 | [Recherche d’itinéraires](TOME2_Ressources/Ressources/Chapitre06/projet_itineraires/README.txt) |
| 7 · [Projets de synthèse et perspectives](TOME2_Ressources/SOMMAIRE.md#chapitre-7) | 26 | 31 | [Les 14 projets](TOME2_Ressources/Ressources/Chapitre07/README.md) |
| **Ensemble** | **256** | **255** | |

Le livre présente 251 blocs de code Python et cinq encadrés consacrés aux commandes, à l’arborescence et à la documentation du projet du chapitre 6. Plusieurs blocs se réunissent dans un module. Les fichiers fournis comprennent aussi des générateurs de données et des tests.

## Premier essai

Ouvrez un terminal à la racine du dépôt. Sous Linux ou macOS, créez un environnement virtuel avec Python 3.12.

```bash
cd TOME2_Ressources
python3.12 -m venv .venv
. .venv/bin/activate
```

Sous Windows, utilisez PowerShell pour effectuer les mêmes opérations.

```powershell
cd TOME2_Ressources
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Avec l’environnement activé, lancez le premier script. Il affiche `120`, la valeur de 5 factorielle.

```bash
python Ressources/Chapitre01/script_01_factorielle_recursive.py
```

Pour exécuter les exemples scientifiques et les projets, installez les bibliothèques depuis le même dossier.

```bash
python -m pip install -r requirements.txt
```

L’ouvrage prend pour référence Python 3.12.14. Le fichier des dépendances fixe les versions des six bibliothèques utilisées. Le chapitre 2 et la version en console du chapitre 6 utilisent seulement la bibliothèque standard. Pour les interfaces, vérifiez que `python -m tkinter` ouvre une fenêtre. Pygame est nécessaire uniquement pour le jeu du serpent et ses tests.

## Du calcul à la vérification

Depuis `TOME2_Ressources`, créez le réseau du chapitre 6, puis recherchez un chemin de A à F.

```bash
cd Ressources/Chapitre06/projet_itineraires
python generer_donnees.py
python main.py A F
python -m tests.verifier
python -m solutions.verifier
```

La durée minimale est de **18 minutes**. Essayez ensuite `python main.py A G` pour traiter une station inaccessible et `python main.py G G` pour un trajet de durée nulle. Le générateur refuse de remplacer le réseau existant. Ne le lancez qu’une fois.

Pour contrôler les projets, partez à nouveau du dossier `TOME2_Ressources`.

```bash
cd Ressources/Chapitre07
python -m unittest -v test_projets
```

Vérifiez que les 36 tests se terminent sans échec ni test ignoré. La suite importe Tk sans ouvrir de fenêtre. Les cinq tests du serpent sont ignorés si Pygame est absent.

## Travailler avec les données

Conservez chaque dossier complet et lancez les programmes depuis le dossier indiqué dans l’index. Certains fichiers définissent uniquement des fonctions ou des classes et se terminent sans affichage. Les exemples 1.4 et 1.30 illustrent respectivement un appel sans cas de base, laissé en commentaire, et un schéma à adapter.

Travaillez sur une copie pour modifier les données. Certains programmes remplacent leurs CSV, leurs figures ou leurs rapports. Les mesures simulées servent à étudier les méthodes. Les scores et les intervalles obtenus s’interprètent dans les conditions de chaque expérience.

© 2026 Saber EL AREM · Eternal Wisdom Press
