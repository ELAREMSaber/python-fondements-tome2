"""Projet 14 : effet de l'effectif d'apprentissage sur les deux modèles.

Lancer : python t2_proj14_courbe_apprentissage.py
Les 360 observations réservées au test ne servent ni à l'entraînement,
ni à la validation. Aucun fichier n'est modifié et aucune fenêtre n'est ouverte.
Les écarts-types décrivent la dispersion entre trois plis, pas un intervalle
de confiance : leurs ensembles d'apprentissage partagent des observations.
"""

import warnings

import numpy as np
from sklearn.datasets import load_digits
from sklearn.exceptions import ConvergenceWarning
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold, train_test_split
from sklearn.neural_network import MLPClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler


def construire_modele(nom):
    """Construit le prétraitement et le modèle avec des réglages fixés."""
    if nom == "logistique":
        classifieur = LogisticRegression(solver="lbfgs", max_iter=1000,
                                        random_state=0)
    elif nom == "MLP":
        classifieur = MLPClassifier(hidden_layer_sizes=(64, 32),
            activation="relu", solver="adam", max_iter=1000, random_state=0)
    else:
        raise ValueError("Modèle attendu : logistique ou MLP.")
    return make_pipeline(StandardScaler(), classifieur)


def main():
    donnees, classes = load_digits(return_X_y=True)
    indices = np.arange(len(classes))
    developpement, test = train_test_split(indices, test_size=0.2,
        stratify=classes, random_state=0)
    X = donnees[developpement]
    y = classes[developpement]
    plis = list(StratifiedKFold(n_splits=3, shuffle=True,
        random_state=0).split(X, y))
    print(f"Développement : {len(y)} ; test réservé : {len(test)}")
    print("Exactitude moyenne +/- écart-type entre trois plis")
    print("Modèle       Fraction Effectif  Apprentissage       Validation")
    for fraction in (0.25, 0.5, 1.0):
        resultats = {"logistique": [], "MLP": []}
        effectifs = []
        avertissements = 0
        for numero, (apprentissage, validation) in enumerate(plis):
            if fraction < 1:
                selection, _ = train_test_split(apprentissage,
                    train_size=fraction, stratify=y[apprentissage],
                    random_state=numero)
            else:
                selection = apprentissage
            effectifs.append(len(selection))
            for nom in resultats:
                modele = construire_modele(nom)
                with warnings.catch_warnings(record=True) as alertes:
                    warnings.simplefilter("always", ConvergenceWarning)
                    modele.fit(X[selection], y[selection])
                avertissements += sum(issubclass(a.category,
                    ConvergenceWarning) for a in alertes)
                resultats[nom].append((
                    modele.score(X[selection], y[selection]),
                    modele.score(X[validation], y[validation])))
        for nom, scores in resultats.items():
            scores = np.asarray(scores)
            moyenne = scores.mean(axis=0)
            dispersion = scores.std(axis=0, ddof=1)
            print(f"{nom:<12} {fraction:5.2f}    {effectifs[0]:4d}   "
                  f"{moyenne[0]:.3f} +/- {dispersion[0]:.3f}   "
                  f"{moyenne[1]:.3f} +/- {dispersion[1]:.3f}")
        if avertissements:
            print(f"Avertissements de convergence : {avertissements}")


if __name__ == "__main__":
    main()
