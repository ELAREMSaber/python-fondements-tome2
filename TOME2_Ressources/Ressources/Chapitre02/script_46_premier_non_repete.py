"""Script 2.46 : Premier caractère de fréquence un, sans relire la chaîne."""

def premier_caractere_unique(chaine):
    """Renvoie le premier caractère de fréquence un, ou None si absent."""
    frequences = {}
    for caractere in chaine:
        frequences[caractere] = frequences.get(caractere, 0) + 1
    # L'ordre d'insertion est celui des premières apparitions.
    for caractere, nombre in frequences.items():
        if nombre == 1:
            return caractere
    return None
