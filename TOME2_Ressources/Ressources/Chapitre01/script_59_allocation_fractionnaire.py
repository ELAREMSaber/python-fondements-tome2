"""Script 1.59 : Allocation gloutonne fractionnaire par rapport gain/budget."""

from math import isfinite

def allocation_fractionnaire(projets: list[tuple[float, float, str]],
                              budget: float, afficher_etapes: bool = False):
    """
    Alloue un budget total sur des projets fractionnables.
    Chaque projet est (budget_requis b_i, gain_max g_i, nom).
    Renvoie (gain_total, liste de (nom, investissement, gain)).
    Stratégie gloutonne : trier par rapport r_i = g_i / b_i, décroissant.
    """
    if type(budget) is not float:
        raise TypeError("Le budget doit être de type float.")
    if not isfinite(budget) or budget < 0:
        raise ValueError("Le budget doit être fini, positif ou nul.")
    # Valider les paramètres avant de construire le classement.
    projets_tries = []
    for b, g, nom in projets:
        if type(b) is not float or type(g) is not float:
            raise TypeError("Les budgets et les gains doivent être de type "
                            "float.")
        if not isfinite(b) or not isfinite(g) or b <= 0 or g < 0:
            raise ValueError("Paramètres invalides : b_i > 0 et g_i >= 0 "
                             "sont requis.")
        r = g / b
        if not isfinite(r) or (g > 0 and r == 0):
            raise ValueError("Le rapport gain/budget est hors de portée "
                             "des flottants.")
        projets_tries.append((r, b, g, nom))
    # Tri par rapport décroissant
    projets_tries.sort(key=lambda t: t[0], reverse=True)

    reste = float(budget)
    gain_total = 0.0
    allocations = []

    if afficher_etapes:
        print(f"Budget total : {budget}")
        print("Projets triés par rapport g/b décroissant :")
        for r, b, g, nom in projets_tries:
            print(f"  {nom} : b={b}, g={g}, r={r:.4f}")

    for r, b, g, nom in projets_tries:
        if reste <= 0:
            break
        investissement = min(b, reste)
        fraction = investissement / b
        gain = fraction * g
        gain_total += gain
        if not isfinite(gain_total):
            raise OverflowError("Le gain total dépasse la plage des "
                                "flottants.")
        reste -= investissement
        allocations.append((nom, investissement, gain))
        if afficher_etapes:
            print(f"-> {nom} : allocation {investissement:.2f} / {b:.2f} "
                  f"({fraction:.2%})")
            print(f"   gain {gain:.2f}, budget restant {reste:.2f}")

    return gain_total, allocations


# Exemple d'utilisation
if __name__ == "__main__":
    # (budget_requis, gain_max, nom)
    projets = [(100.0, 120.0, "P1"),
               (200.0, 240.0, "P2"),
               (50.0, 80.0, "P3"),
               (120.0, 100.0, "P4")]
    budget = 220.0
    gain_total, allocations = allocation_fractionnaire(projets, budget,
                                                       afficher_etapes=True)
    print(f"\nGain total : {gain_total:.2f}")
    for nom, investissement, g in allocations:
        print(f"  - {nom} : investissement {investissement:.2f}, "
              f"gain {g:.2f}")
