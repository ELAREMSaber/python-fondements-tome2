"""Présentation commune à la console et à l'interface graphique."""

def formater_itineraire(resultat):
    """Formate le résultat de chercher_itineraire, sans calcul."""
    if resultat is None:
        return "Aucun itinéraire disponible."
    chemin, cout = resultat
    return ("Itinéraire : " + " -> ".join(chemin)
            + f"\nDurée minimale : {cout} min")
