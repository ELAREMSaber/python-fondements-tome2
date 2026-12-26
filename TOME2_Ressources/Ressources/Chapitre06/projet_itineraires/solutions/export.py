import csv

def exporter_itineraire(chemin_fichier, resultat):
    """Crée un fichier CSV sans écraser un fichier existant."""
    if resultat is None:
        raise ValueError("Aucun itinéraire à exporter.")
    stations, _ = resultat
    with open(chemin_fichier, "x", encoding="utf-8", newline="") as fichier:
        ecrivain = csv.writer(fichier)
        ecrivain.writerow(["ordre", "station"])
        ecrivain.writerows(enumerate(stations, start=1))
