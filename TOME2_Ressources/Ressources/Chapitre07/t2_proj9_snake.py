"""Jeu du serpent : logique testable et affichage pygame créé dans main."""

import random
import pygame

LARGEUR, HAUTEUR = 640, 480
CASE = 20
COLONNES, LIGNES = LARGEUR // CASE, HAUTEUR // CASE
BANDEAU = 30
IMAGES_PAR_SECONDE = 60
DEPLACEMENTS_PAR_SECONDE = 10
EVENEMENT_DEPLACEMENT = pygame.USEREVENT + 1

DIRECTIONS = {
    "GAUCHE": (-1, 0), "DROITE": (1, 0),
    "HAUT": (0, -1), "BAS": (0, 1),
}
OPPOSEES = {
    "GAUCHE": "DROITE", "DROITE": "GAUCHE",
    "HAUT": "BAS", "BAS": "HAUT",
}


def placer_nourriture(serpent, generateur):
    """Choisit une case libre, ou renvoie None si la grille est remplie."""
    occupees = set(serpent)
    libres = [(x, y) for y in range(LIGNES) for x in range(COLONNES)
              if (x, y) not in occupees]
    return generateur.choice(libres) if libres else None


def nouvelle_partie(generateur):
    """Construit l'état initial sans ouvrir de fenêtre."""
    serpent = [(COLONNES // 2, LIGNES // 2)]
    nourriture = placer_nourriture(serpent, generateur)
    return serpent, "DROITE", nourriture, 0, False


def avancer(serpent, direction):
    """Calcule la position suivante de la tête, avec bords traversants."""
    dx, dy = DIRECTIONS[direction]
    x, y = serpent[0]
    return (x + dx) % COLONNES, (y + dy) % LIGNES


def mettre_a_jour(serpent, direction, nourriture, score, generateur):
    """Modifie le serpent en place ; renvoie l'état et la fin de partie."""
    tete = avancer(serpent, direction)
    mange = tete == nourriture
    # Sans croissance, la case de la queue sera libérée pendant ce pas.
    corps_collision = serpent if mange else serpent[:-1]
    if tete in corps_collision:
        return serpent, direction, nourriture, score, True
    serpent.insert(0, tete)
    if mange:
        score += 1
        nourriture = placer_nourriture(serpent, generateur)
    else:
        serpent.pop()
    return serpent, direction, nourriture, score, nourriture is None


def choisir_direction(direction, demandee, touche):
    """Refuse le demi-tour par rapport au dernier déplacement effectué."""
    touches = {
        pygame.K_LEFT: "GAUCHE", pygame.K_q: "GAUCHE", pygame.K_a: "GAUCHE",
        pygame.K_RIGHT: "DROITE", pygame.K_d: "DROITE",
        pygame.K_UP: "HAUT", pygame.K_z: "HAUT", pygame.K_w: "HAUT",
        pygame.K_DOWN: "BAS", pygame.K_s: "BAS",
    }
    nouvelle = touches.get(touche)
    if nouvelle is not None and nouvelle != OPPOSEES[direction]:
        return nouvelle
    return demandee


def dessiner(ecran, police, serpent, nourriture, score, termine):
    """Dessine un état : tête noire, corps gris et nourriture circulaire."""
    ecran.fill("white")
    if nourriture is not None:
        x, y = nourriture
        centre = (x * CASE + CASE // 2, BANDEAU + y * CASE + CASE // 2)
        pygame.draw.circle(ecran, "black", centre, CASE // 2 - 3, width=2)
    for i, (x, y) in enumerate(serpent):
        rectangle = pygame.Rect(x * CASE, BANDEAU + y * CASE, CASE, CASE)
        pygame.draw.rect(ecran, "black" if i == 0 else "gray", rectangle)
        pygame.draw.rect(ecran, "white", rectangle, width=1)
    texte = police.render(f"Score : {score}", True, "black")
    ecran.blit(texte, (8, 5))
    if termine:
        resultat = "Grille remplie !" if nourriture is None else "Collision !"
        texte = police.render(
            resultat + " R : rejouer ; Échap : quitter", True, "black"
        )
        zone = texte.get_rect(center=(LARGEUR // 2, BANDEAU + HAUTEUR // 2))
        pygame.draw.rect(ecran, "white", zone.inflate(12, 8))
        ecran.blit(texte, zone)
    pygame.display.flip()


def main():
    """Crée la fenêtre, traite les événements et libère pygame en sortie."""
    pygame.init()
    try:
        ecran = pygame.display.set_mode((LARGEUR, HAUTEUR + BANDEAU))
        pygame.display.set_caption("Jeu du serpent")
        horloge = pygame.time.Clock()
        police = pygame.font.SysFont(None, 24)
        generateur = random.Random()
        serpent, direction, nourriture, score, termine = nouvelle_partie(generateur)
        demandee = direction
        pygame.time.set_timer(
            EVENEMENT_DEPLACEMENT, int(1000 / DEPLACEMENTS_PAR_SECONDE)
        )
        en_cours = True
        while en_cours:
            for evenement in pygame.event.get():
                if evenement.type == pygame.QUIT:
                    en_cours = False
                elif evenement.type == pygame.KEYDOWN:
                    if evenement.key == pygame.K_ESCAPE:
                        en_cours = False
                    elif evenement.key == pygame.K_r and termine:
                        (
                            serpent, direction, nourriture, score, termine
                        ) = nouvelle_partie(generateur)
                        demandee = direction
                    elif not termine:
                        demandee = choisir_direction(
                            direction, demandee, evenement.key
                        )
                elif evenement.type == EVENEMENT_DEPLACEMENT and not termine:
                    direction = demandee
                    serpent, direction, nourriture, score, termine = mettre_a_jour(
                        serpent, direction, nourriture, score, generateur
                    )
                if not en_cours:
                    break
            if en_cours:
                dessiner(ecran, police, serpent, nourriture, score, termine)
                horloge.tick(IMAGES_PAR_SECONDE)
    finally:
        pygame.quit()


if __name__ == "__main__":
    main()
