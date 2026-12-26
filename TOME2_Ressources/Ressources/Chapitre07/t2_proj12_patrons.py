import numpy as np
import t2_proj12_sentiment as corpus

LIBELLES = ['est X et bien documenté', 'fonctionne correctement et reste X',
    'est X et mal documenté', 'ne fonctionne pas et reste X']

def evaluer_par_patron(donnees: list[tuple[str, int]]) -> None:
    """Retient tour à tour un patron entier de phrases pour le test."""
    textes = np.array([corpus.nettoyer_texte(texte) for texte, _ in donnees])
    y = np.array([etiquette for _, etiquette in donnees])
    # construire_donnees alterne les quatre patrons : 1, 1, 0, 0, 1, 1, ...
    assert (y == np.array([1, 1, 0, 0] * (len(y) // 4))).all()
    patron = np.arange(len(y)) % 4
    print('=== Test sur un patron jamais vu ===')
    for numero, libelle in enumerate(LIBELLES):
        test = patron == numero
        modele = corpus.creer_pipeline().fit(textes[~test], y[~test])
        exactitude = modele.score(textes[test], y[test])
        print(f'patron {numero} retenu : exactitude = {exactitude:.3f}'
            f'   ({libelle})')

if __name__ == '__main__':
    evaluer_par_patron(corpus.construire_donnees())
