from itertools import combinations
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import RepeatedStratifiedKFold, cross_val_score
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier

def comparer_par_validation_croisee(chemin: str) -> dict:
    """Compare les modèles sur les mêmes 5 plis, répétés 10 fois."""
    df = pd.read_csv(chemin)
    X = df[['x1', 'x2', 'x3', 'x4']].values
    y = df['classe'].values
    validation = RepeatedStratifiedKFold(n_splits=5, n_repeats=10,
        random_state=0)
    decoupages = list(validation.split(X, y))
    modeles = {'k-NN': KNeighborsClassifier(n_neighbors=5),
        'Logistique': LogisticRegression(max_iter=1000),
        'Arbre': DecisionTreeClassifier(max_depth=5, random_state=0)}
    resultats = {}
    print('=== Validation croisee : 5 plis x 10 repetitions ===')
    for nom, modele in modeles.items():
        scores = cross_val_score(make_pipeline(StandardScaler(), modele),
            X, y, cv=decoupages)
        resultats[nom] = scores
        print(f'{nom:<12}: moyenne {scores.mean():.3f}, '
            f'ecart-type entre plis {scores.std(ddof=1):.3f}')
    print('=== Differences appariees A - B ===')
    for nom_a, nom_b in combinations(resultats, 2):
        differences = resultats[nom_a] - resultats[nom_b]
        print(f'{nom_a} - {nom_b} : moyenne {differences.mean():+.3f}, '
            f'ecart-type {differences.std(ddof=1):.3f}')
    return resultats

if __name__ == '__main__':
    comparer_par_validation_croisee('donnees_tabulaires_synthetiques.csv')
