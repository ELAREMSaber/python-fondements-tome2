"""
Démonstration de l'utilisation conjointe de :
    - GrapheOriente pour modéliser les dépendances ;
    - FilePriorite (basée sur un TasBinaire) pour ordonnancer des tâches
      en fonction de leur priorité, sous contrainte de dépendances.

Scénario :
    A (prio 3, pas de dépendances)
    B (prio 1, dépend de A)
    C (prio 2, dépend de A)
    D (prio 4, dépend de B et C)
    E (prio 5, dépend de D)
"""

from structures_avancees import FilePriorite, GrapheOriente

def demo_planification_taches() -> None:
    # 1) Définition du graphe de dépendances
    graphe = GrapheOriente()
    graphe.ajouter_arete("A", "B")
    graphe.ajouter_arete("A", "C")
    graphe.ajouter_arete("B", "D")
    graphe.ajouter_arete("C", "D")
    graphe.ajouter_arete("D", "E")

    print("Voisins de A :", graphe.voisins("A"))  # ['B', 'C']

    # Dépendances explicites de chaque tâche (prédécesseurs)
    dependances = {
        "A": [],
        "B": ["A"],
        "C": ["A"],
        "D": ["B", "C"],
        "E": ["D"],
    }

    # Copie mutable : dépendances restantes à satisfaire
    dependances_restantes = {
        tache: set(predecesseurs)
        for tache, predecesseurs in dependances.items()
    }

    # Priorités associées aux tâches
    priorites = {
        "A": 3,
        "B": 1,
        "C": 2,
        "D": 4,
        "E": 5,
    }

    # 2) Structures pour le suivi de l'ordonnancement
    file_prio = FilePriorite()
    taches_executees = set()
    dans_file = set()

    # Initialisation : tâches sans dépendances (ici uniquement A)
    for tache, preds in dependances.items():
        if not preds:
            file_prio.inserer(priorites[tache], tache)
            dans_file.add(tache)

    # ------------------------------------------------------------
    # 3) Boucle principale : extraction par priorité + libération
    #    des successeurs lorsque leurs dépendances sont satisfaites.
    # ------------------------------------------------------------
    ordre_execution = []

    while not file_prio.est_vide():
        priorite, tache = file_prio.extraire_min()
        dans_file.remove(tache)

        # Évite toute re-exécution accidentelle
        if tache in taches_executees:
            continue

        taches_executees.add(tache)
        ordre_execution.append(tache)

        # Pour chaque successeur, on retire la dépendance
        # correspondant à la tâche que l'on vient d'exécuter.
        for succ in graphe.voisins(tache):
            if succ in taches_executees:
                continue

            dependances_restantes[succ].discard(tache)

            # Si toutes les dépendances de succ sont satisfaites
            # et que succ n'est pas déjà en file, on peut l'ajouter.
            if not dependances_restantes[succ] and succ not in dans_file:
                file_prio.inserer(priorites[succ], succ)
                dans_file.add(succ)

    if len(taches_executees) != len(dependances):
        bloquees = sorted(set(dependances) - taches_executees)
        raise ValueError(
            f"Dépendances cycliques ou incohérentes ; tâches bloquées : {bloquees}"
        )

    print("Ordre d'exécution :", ordre_execution)

if __name__ == "__main__":
    demo_planification_taches()
