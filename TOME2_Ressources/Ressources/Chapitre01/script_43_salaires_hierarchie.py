"""Script 1.43 : Somme récursive des salaires dans un organigramme."""

def cout_total_salaire(organigramme, employe):
    """
    Calcule le coût total en salaires pour un employé donné.

    Le calcul inclut le salaire de l'employé lui-même ainsi que
    les salaires de tous ses subordonnés directs ou indirects.
    """
    info = organigramme[employe]
    total = info['salaire']
    # Ajout récursif du coût salarial de chaque subordonné.
    for subordonne in info['subordonnes']:
        total += cout_total_salaire(organigramme, subordonne)

    return total


# Exemple minimal d'utilisation
if __name__ == "__main__":
    organigramme = {
        'Alice': {'salaire': 120000, 'subordonnes': ['Bob', 'Claire']},
        'Bob': {'salaire': 90000, 'subordonnes': []},
        'Claire': {'salaire': 95000, 'subordonnes': ['Samy']},
        'Samy': {'salaire': 70000, 'subordonnes': []}}

    print(cout_total_salaire(organigramme, 'Alice'))   # 375000
    print(cout_total_salaire(organigramme, 'Claire'))  # 165000
