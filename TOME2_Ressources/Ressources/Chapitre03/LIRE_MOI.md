# Chapitre 3 : programmes complets

Ce dossier contient 47 fichiers Python. Les 46 scripts numérotés du livre ont chacun
un fichier. Le dernier fichier propose une expérience complémentaire. Les préfixes
des fichiers diffèrent parfois des numéros du livre. Par exemple, le script 3.18
correspond à `42_pandas_premiere_jointure.py`.
Exécuter les programmes depuis ce dossier : les fichiers CSV sont lus et écrits
dans le répertoire courant.

## Environnement

Les programmes ont été exécutés avec Python 3.12.14, NumPy 2.3.5, pandas 2.2.3,
Matplotlib 3.10.8 et SciPy 1.17.0. Le fichier requirements.txt fixe ces versions.
SciPy fournit le quantile de Student employé dans le calcul d'incertitude.

    python -m venv .venv
    source .venv/bin/activate
    python -m pip install -r requirements.txt

Dans PowerShell sous Windows, remplacer la commande d'activation par :

    .venv\Scripts\Activate.ps1

## Préparer les données

Exécuter les générateurs dans cet ordre :

    python 06_gen_mesures_ressort.py
    python 10_gen_mesures_ressort_brutes.py
    python 13_gen_temperature_journaliere.py
    python 18_gen_mesures_ressort_nettoyees.py
    python 28_gen_traction_acier.py
    python 30_gen_qualite_air_villes.py

Ils remplacent leurs fichiers CSV de sortie. Utiliser un dossier réservé à ces
exemples, sans données originales à conserver. Les autres scripts peuvent ensuite
être lancés séparément, en respectant l'origine des données précisée dans leur code.
La colonne de déformation du fichier traction_acier.csv s'appelle deformation,
sans accent, dans tous les programmes.

## Fichiers 42 à 47

- 42_pandas_premiere_jointure.py : première jointure contrôlée, à lire après le fichier 17.
- 43_ajustement_incertitude.py : erreur type et intervalle de confiance de la pente,
  à lire après le fichier 27. Il utilise mesures_ressort_nettoyees.csv.
- 44_residus_traction.py : diagnostic d'un modèle affine inadapté sur l'essai complet,
  à lire après le fichier 29. Il utilise traction_acier.csv.
- 45_sol_exo_jointure.py : correction de l'exercice de jointure et d'étalonnage.
- 46_sol_exo_air_correlation_partielle.py : retrait du facteur commun dans la
  correction de l'exercice de corrélation ; utilise qualite_air_villes.csv.
- 47_precision_traction.py : comparaison de 5, 50 et 200 observations sur un
  même domaine élastique ; précise le sens des intervalles de confiance.
  Ce complément autonome ne remplace pas traction_acier.csv.

Le fichier 29 contient le tracé de l’essai de traction. Les fichiers 37 à 41
contiennent les tracés des solutions. Les listings imprimés conservent les calculs
et les interprétations, tandis que ces fichiers fournissent les instructions
complètes de présentation graphique. Fermer chaque fenêtre Matplotlib pour
poursuivre l'exécution ; un traitement sans affichage peut utiliser le moteur Agg.

Les données sont synthétiques. Les graines fixées reproduisent les tirages dans
l'environnement indiqué ; des versions différentes peuvent modifier les affichages
ou les dernières décimales. Les nombres imprimés sont arrondis ; les calculs
utilisent les valeurs non arrondies.
