"""Compare deux modèles sur trente réalisations du problème des deux lunes."""

import csv
from pathlib import Path
import warnings

import numpy as np
from sklearn.datasets import make_moons
from sklearn.exceptions import ConvergenceWarning
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

N_GRAINES = 30


def evaluer(graine: int) -> tuple[float, float, bool]:
    """Renvoie les deux exactitudes et la présence d'un avertissement."""
    X, y = make_moons(n_samples=500, noise=0.25, random_state=graine)
    X_app, X_test, y_app, y_test = train_test_split(
        X, y, test_size=0.3, random_state=graine, stratify=y)
    logistique = make_pipeline(StandardScaler(), LogisticRegression())
    reseau = make_pipeline(StandardScaler(), MLPClassifier(
        hidden_layer_sizes=(20, 20), activation="tanh", solver="adam",
        max_iter=3000, random_state=graine))
    logistique.fit(X_app, y_app)
    with warnings.catch_warnings(record=True) as messages:
        warnings.simplefilter("always", ConvergenceWarning)
        reseau.fit(X_app, y_app)
    non_converge = False
    for message in messages:
        if issubclass(message.category, ConvergenceWarning):
            non_converge = True
        else:
            warnings.warn(message.message, message.category, stacklevel=2)
    return (float(logistique.score(X_test, y_test)),
            float(reseau.score(X_test, y_test)), non_converge)


def main() -> None:
    reference = evaluer(42)
    print(f"Graine 42 : logistique {reference[0]:.3f}, MLP {reference[1]:.3f}")
    resultats = [evaluer(graine) for graine in range(N_GRAINES)]
    scores = np.array([ligne[:2] for ligne in resultats])
    differences = scores[:, 1] - scores[:, 0]
    print(f"{N_GRAINES} graines : moyenne +/- ecart-type")
    for numero, nom in enumerate(["Logistique", "MLP"]):
        print(f"{nom:<12}: {scores[:, numero].mean():.3f} +/- "
              f"{scores[:, numero].std(ddof=1):.3f}")
    print(f"Ecart MLP - logistique : {differences.mean():.3f}")
    print(f"Erreur type de cet ecart : "
          f"{differences.std(ddof=1) / np.sqrt(N_GRAINES):.3f}")
    print(f"MLP meilleur : {(differences > 0).sum()}, "
          f"egalite : {(differences == 0).sum()}, "
          f"moins bon : {(differences < 0).sum()}")
    print(f"Avertissements de convergence : "
          f"{sum(ligne[2] for ligne in resultats)}/{N_GRAINES}")
    if reference[2]:
        print("Avertissement de convergence pour la graine 42.")
    with Path("resultats_deux_lunes.csv").open(
            "w", newline="", encoding="utf-8") as fichier:
        writer = csv.writer(fichier)
        writer.writerow(["graine", "exactitude_logistique", "exactitude_mlp",
                         "avertissement_convergence"])
        for graine, ligne in enumerate(resultats):
            writer.writerow([graine, *ligne])


if __name__ == "__main__":
    main()
