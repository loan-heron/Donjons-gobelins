import random
from copy import deepcopy


class Heros:
    def __init__(
        self, nom, role, pv_max, pv, potion, attaque_min, attaque_max, xp=0
    ):
        self.nom = nom
        self.role = role
        self.pv_max = pv_max
        self.pv = pv
        self.potion = potion
        self.attaque = (attaque_min, attaque_max)
        self.xp = xp

    def afficher_etat(self):
        if self.pv >= self.pv_max * 0.8:
            etat = "Très bonne santé"
        elif self.pv >= self.pv_max * 0.6:
            etat = "Bonne santé"
        elif self.pv >= self.pv_max * 0.4:
            etat = "Santé moyenne"
        else:
            etat = "Santé critique"

        print(
            "{} ({}) : {} / {} PV | {} potion(s) | {} XP - {}".format(
                self.nom,
                self.role,
                self.pv,
                self.pv_max,
                self.potion,
                self.xp,
                etat,
            )
        )


HEROS_DISPONIBLES = [
    Heros("Lucas", "archer", 140, 140, 3, 10, 20, 5),
    Heros("Loan", "magicien", 130, 130, 4, 10, 20),
    Heros("Evan", "chevalier", 170, 170, 2, 10, 18),
    Heros("Lagertha", "valkyrie", 110, 110, 3, 13, 22),
]


class monstre:
    def __init__(self, nom, pv, attaque_min, attaque_max, xp):
        self.nom = nom
        self.pv_monstre = pv
        self.attaque = (attaque_min, attaque_max)
        self.xp = xp

    def degat_monstre(self):
        return random.randint(*self.attaque)


class potion:
    def __init__(self, nom, capacite, taux=None):
        self.nom = nom
        self.capacite = capacite
        self.taux = taux

    def utiliser_potion(self, cible):
        raise NotImplementedError("Cette potion doit définir son effet.")


class potion_regeneration(potion):
    def __init__(self, nom="Potion de soin", capacite=25, taux=40):
        super().__init__(nom, capacite, taux)

    def utiliser_potion(self, heros):
        soin = random.randint(self.capacite, self.taux)
        pv_avant = heros.pv
        heros.pv = min(heros.pv + soin, heros.pv_max)
        return heros.pv - pv_avant


class potion_degats(potion):
    def utiliser_potion(self, monstre_cible):
        pv_avant = monstre_cible.pv_monstre
        monstre_cible.pv_monstre = max(
            0, monstre_cible.pv_monstre - self.capacite
        )
        return pv_avant - monstre_cible.pv_monstre


MONSTRES = (
    ("Gobelin", 40, 5, 10, 20),
    ("Orc", 70, 8, 15, 50),
    ("Boss", 120, 12, 22, 150),
)


def creer_monstre(donnees):
    return monstre(*donnees)


def demander_choix():
    while True:
        try:
            choix = input("\n1. Attaquer  2. Boire une potion  3. Fuir\nVotre choix : ")
        except EOFError:
            return "0"
        if choix in ("1", "2", "3"):
            return choix
        print("Choix invalide. Entrez 1, 2 ou 3.")


def attaquer(heros, adversaire):
    degats = random.randint(*heros.attaque)
    adversaire.pv_monstre = max(0, adversaire.pv_monstre - degats)
    print(
        "{} attaque {} et inflige {} dégâts.".format(
            heros.nom, adversaire.nom, degats
        )
    )
    return degats


def utiliser_potion(heros, potion_soin):
    if heros.potion <= 0:
        print("Vous n'avez plus de potion.")
        return False

    soin = potion_soin.utiliser_potion(heros)
    heros.potion -= 1
    print("Vous récupérez {} PV.".format(soin))
    return True


def tenter_fuite(heros):
    if random.randint(1, 2) == 1:
        print("Vous avez réussi à fuir du donjon.")
        return True

    degats = random.randint(5, 10)
    heros.pv = max(0, heros.pv - degats)
    print("La fuite échoue : vous perdez {} PV.".format(degats))
    return False


def gerer_tour_combat(heros, adversaire, choix=None):
    if choix is None:
        choix = demander_choix()

    if choix == "0":
        return "fuite"
    if choix == "1":
        attaquer(heros, adversaire)
    elif choix == "2":
        if not utiliser_potion(heros, potion_regeneration()):
            return "continue"
    elif choix == "3":
        if tenter_fuite(heros):
            return "fuite"
        if heros.pv <= 0:
            return "heros_mort"
    else:
        raise ValueError("Le choix doit être 0, 1, 2 ou 3.")

    if adversaire.pv_monstre <= 0:
        heros.xp += adversaire.xp
        print("{} est vaincu ! Vous gagnez {} XP.".format(adversaire.nom, adversaire.xp))
        return "monstre_vaincu"

    degats = adversaire.degat_monstre()
    heros.pv = max(0, heros.pv - degats)
    print("{} riposte et inflige {} dégâts.".format(adversaire.nom, degats))
    if heros.pv <= 0:
        return "heros_mort"
    return "continue"


def combattre_salle(heros, donnees_monstre, numero_salle):
    adversaire = creer_monstre(donnees_monstre)
    print("\n--- Salle {} : {} ---".format(numero_salle, adversaire.nom))

    while heros.pv > 0 and adversaire.pv_monstre > 0:
        heros.afficher_etat()
        resultat = gerer_tour_combat(heros, adversaire)
        if resultat != "continue":
            return resultat

    return "heros_mort" if heros.pv <= 0 else "monstre_vaincu"


def boucle_donjon(heros):
    for numero_salle, donnees_monstre in enumerate(MONSTRES, start=1):
        resultat = combattre_salle(heros, donnees_monstre, numero_salle)
        if resultat == "fuite":
            return "fuite"
        if resultat == "heros_mort":
            return "defaite"
    return "victoire"


def afficher_fin(resultat, heros):
    messages = {
        "victoire": "Victoire ! Vous avez traversé tout le donjon.",
        "defaite": "Défaite : votre héros est tombé au combat.",
        "fuite": "Vous avez abandonné le donjon.",
    }
    print("\n{}".format(messages[resultat]))
    print("PV restants : {} / {}".format(heros.pv, heros.pv_max))
    print("Potions restantes : {}".format(heros.potion))
    print("Score d'XP : {}".format(heros.xp))


def afficher_heros_disponibles():
    print("\nHéros disponibles :")
    for index, heros in enumerate(HEROS_DISPONIBLES, start=1):
        print(
            "{}. {} ({}) - {} PV, {} potion(s), attaque {}-{}"
            .format(
                index,
                heros.nom,
                heros.role,
                heros.pv_max,
                heros.potion,
                heros.attaque[0],
                heros.attaque[1],
            )
        )


def choisir_heros():
    afficher_heros_disponibles()
    while True:
        try:
            choix = input("Choisissez un héros (1-{}) : ".format(len(HEROS_DISPONIBLES)))
        except EOFError:
            return None
        if choix.isdigit() and 1 <= int(choix) <= len(HEROS_DISPONIBLES):
            heros = HEROS_DISPONIBLES[int(choix) - 1]
            print("{} rejoint l'aventure !".format(heros.nom))
            return heros
        print("Choix invalide.")


def afficher_regles():
    print(
        "\nBattez les trois monstres du donjon. À chaque tour, attaquez, "
        "utilisez une potion ou tentez de fuir. Une fuite ratée fait perdre "
        "5 à 10 PV. Les potions rendent 25 à 40 PV et chaque monstre vaincu "
        "rapporte de l'XP."
    )


def main():
    heros_selectionne = HEROS_DISPONIBLES[0]
    while True:
        print(
            "\n=== LE DONJON DES GOBELINS ===\n"
            "Héros choisi : {} ({})\n"
            "1. Jouer\n2. Changer de héros\n3. Règles\n0. Quitter".format(
                heros_selectionne.nom, heros_selectionne.role
            )
        )
        try:
            choix = input("Votre choix : ")
        except EOFError:
            print("\nAu revoir !")
            return

        if choix == "1":
            heros = deepcopy(heros_selectionne)
            afficher_fin(boucle_donjon(heros), heros)
        elif choix == "2":
            nouveau_heros = choisir_heros()
            if nouveau_heros is not None:
                heros_selectionne = nouveau_heros
        elif choix == "3":
            afficher_regles()
        elif choix == "0":
            print("Au revoir !")
            return
        else:
            print("Choix invalide. Entrez 0, 1, 2 ou 3.")


if __name__ == "__main__":
    main()
