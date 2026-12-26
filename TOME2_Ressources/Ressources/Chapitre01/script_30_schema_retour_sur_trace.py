"""Script 1.30 : Schéma abstrait de retour sur trace à adapter au problème."""

def retour_sur_trace(solution_partielle):
    """Explore récursivement les solutions possibles."""
    # Une solution complète a été construite.
    if est_complete(solution_partielle):
        traiter_solution(solution_partielle)
        return
    # Parcours des choix encore possibles.
    for choix in choix_possibles(solution_partielle):
        # Le choix est ajouté provisoirement.
        ajouter(choix, solution_partielle)
        # On poursuit seulement si les contraintes sont respectées.
        if est_admissible(solution_partielle):
            retour_sur_trace(solution_partielle)
        # Le choix est annulé avant d'essayer le suivant.
        retirer(choix, solution_partielle)
