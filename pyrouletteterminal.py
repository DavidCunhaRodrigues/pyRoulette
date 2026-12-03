import random

class Bonus:
    def __init__(self, nom, effet):
        self.nom = nom
        self.effet = effet

    def appliquer(self, cible):
        self.effet(cible)


    def effet_doudoune(cible):
        cible.doudoune_active = True
        cible.tours_doudoune = 2
        print("Vous avez reçu une doudoune ! Vous êtes protégé pour le prochain tour.")


    def effet_loupe(cible):

        balle = 'réelle' if jeu.canon.balles_reelles > 0 else 'factice'
        print(f"Vous utilisez une loupe pour voir la prochaine balle dans le canon. La prochaine balle est {balle}.")

    @staticmethod
    def effet_boisson_energetique(cible):
        cible.points_de_vie += 1
        print("Vous avez bu une boisson énergétique et avez restauré 1 point de vie.")

class Personnage:
    def __init__(self, points_de_vie):
        self.points_de_vie = points_de_vie

    def perdre_vie(self, points):
        self.points_de_vie -= points
        print(f"Le personnage perd {points} points de vie. Points de vie restants : {self.points_de_vie}")

    def est_en_vie(self):
        return self.points_de_vie > 0

class JoueurHumain(Personnage):
    def __init__(self, points_de_vie):
        super().__init__(points_de_vie)
        self.inventaire = []

    def choisir_action(self):
        return input("Choisissez une action (t: Tirer sur l'adversaire, r: Tirer sur vous-même): ")

    def utiliser_bonus(self):
        if not self.inventaire:
            return None

        print("Inventaire des bonus:")
        for i, bonus in enumerate(self.inventaire):
            print(f"{i + 1}: {bonus.nom}")

        choix = input("Choisissez un bonus à utiliser (entrez le numéro ou appuyez sur Entrée pour passer): ")
        if choix.isdigit():
            index = int(choix) - 1
            if 0 <= index < len(self.inventaire):
                return self.inventaire.pop(index)
        return None

    def afficher_inventaire(self):
        print("Inventaire du joueur:")
        if self.inventaire:
            for i, bonus in enumerate(self.inventaire):
                print(f"{i + 1}: {bonus.nom}")
        else:
            print("L'inventaire est vide.")

    def ajouter_inventaire(self, bonus):
        if len(self.inventaire) < 2:
            self.inventaire.append(bonus)
        else:
            print("L'inventaire est plein, impossible d'ajouter un nouveau bonus.")

class Adversaire(Personnage):
    def choisir_action(self):
        return random.choice(["t", "r"])

import random

class Canon:
    def __init__(self, balles_reelles, balles_factices):
        self.balles_reelles = balles_reelles
        self.balles_factices = balles_factices

    def tirer_balle(self, cible, action, tireur):
        balle_reelle = random.choice([True, False])

        if self.balles_reelles == 0 and self.balles_factices == 0:
            print("Il n'y a plus de balles dans le canon. La manche est finie.")
            return False

        if action == "t":
            if balle_reelle and self.balles_reelles > 0:
                self.balles_reelles -= 1
                if 'doudoune_active' in cible.__dict__ and cible.__dict__['doudoune_active']:
                    cible.__dict__['doudoune_active'] = False
                    print("La doudoune a absorbé le tir !")
                else:
                    if tireur == "Le joueur":
                        print("Vous tirez sur l'adversaire !")
                        cible.perdre_vie(1)
                    else:
                        print("L'adversaire tire sur vous !")
                        cible.perdre_vie(1)
            elif not balle_reelle and self.balles_factices > 0:
                self.balles_factices -= 1
                if tireur == "Le joueur":
                    print("La balle était factice. Vous pouvez rejouer !")
                else:
                    print("La balle était factice. C'est au tour de l'adversaire.")
            return True

        elif action == "r":
            if self.balles_factices > 0:
                self.balles_factices -= 1
                if balle_reelle:
                    print("La balle était réelle, mais vous avez choisi de tirer sur vous-même.")
                    if 'doudoune_active' in cible.__dict__ and cible.__dict__['doudoune_active']:
                        print("La doudoune a absorbé le tir !")
                    else:
                        cible.perdre_vie(1)
                else:
                    print("La balle était factice. Vous pouvez rejouer !")
                return True
            else:
                print("Il n'y a pas de balle factice dans le canon.")
                return False



    def afficher_balles_restantes(self):
        print(f"Balles réelles restantes : {self.balles_reelles}, Balles factices restantes : {self.balles_factices}")

class Jeu:
    def __init__(self):
        self.joueur = None
        self.adversaire = None
        self.canon = None
        self.bonus_disponibles = [Bonus("Boisson énergétique", Bonus.effet_boisson_energetique),
                                  Bonus("Doudoune", Bonus.effet_doudoune),
                                  Bonus("Loupe", Bonus.effet_loupe)]

    def initialiser_manche(self, balles_reelles, balles_factices, points_de_vie):
        self.joueur = JoueurHumain(points_de_vie)
        self.adversaire = Adversaire(points_de_vie)
        self.canon = Canon(balles_reelles, balles_factices)

    def demarrer_partie(self):
        print("Début de la partie !")
        for manche in range(1, 4):
            vainqueur_manche = self.jouer_manche(manche)
            if manche < 3:
                pause()
            else:
                if isinstance(vainqueur_manche, JoueurHumain):
                    print("Le joueur a gagné la partie !")
                else:
                    print("L'adversaire a gagné la partie !")
        self.afficher_resultat_final()


    def jouer_manche(self, num_manche):
        if num_manche == 1:
            self.initialiser_manche(3, 2, 2)
        elif num_manche == 2:
            self.initialiser_manche(4, 3, 2)
        elif num_manche == 3:
            self.initialiser_manche(4, 6, 1)

        separateur(f"MANCHE {num_manche}")
        while self.joueur.est_en_vie() and self.adversaire.est_en_vie() and (self.canon.balles_reelles + self.canon.balles_factices > 0):
            self.gerer_tour_joueur()
            if not self.adversaire.est_en_vie():
                print("Le joueur a gagné la manche !")
                return self.joueur
            if not self.joueur.est_en_vie():
                print("L'adversaire a gagné la manche !")
                return self.adversaire
            if self.adversaire.est_en_vie() and (self.canon.balles_reelles + self.canon.balles_factices > 0):
                pause()
                self.gerer_tour_adversaire()
            pause()


    def gerer_tour_joueur (self):
        separateur("VOTRE TOUR")
        afficher_etat(self.joueur, self.adversaire, self.canon)

        bonus_aleatoire = random.choice(self.bonus_disponibles)
        print(f"Vous avez obtenu le bonus : {bonus_aleatoire.nom}")

        choix_bonus = input("Bonus : (u) utiliser maintenant, (i) ranger dans l'inventaire, (a) utiliser un bonus de l'inventaire, Entrée pour ignorer : ")
        if choix_bonus == "u":
            bonus_aleatoire.appliquer(self.joueur)
            print(f"Vous avez utilisé le bonus : {bonus_aleatoire.nom}")
        elif choix_bonus == "i":
            self.joueur.ajouter_inventaire(bonus_aleatoire)
        elif choix_bonus == "a":
            bonus = self.joueur.utiliser_bonus()
            if bonus:
                print(f"Vous avez utilisé le bonus de votre inventaire : {bonus.nom}")

        action = self.joueur.choisir_action()

        if action == "r" and not self.canon.tirer_balle(self.joueur, action, "Le joueur"):
            print("La balle était factice. Vous pouvez rejouer !")
            action = self.joueur.choisir_action()
        if action == "t":
            self.canon.tirer_balle(self.adversaire, action, "Le joueur")

    def gerer_tour_adversaire(self):
        separateur("TOUR DE L'ADVERSAIRE")
        afficher_etat(self.joueur, self.adversaire, self.canon)
        action = self.adversaire.choisir_action()
        print(f"L'adversaire choisit de tirer sur {'vous' if action == 't' else 'lui-même'} !")

        while action == "r" and not self.canon.tirer_balle(self.adversaire, action, "L'adversaire"):
            print("L'adversaire peut rejouer !")
            action = self.adversaire.choisir_action()

        if action == "t":
            self.canon.tirer_balle(self.joueur, action, "L'adversaire")

    def afficher_resultat_final(self):
        if not self.joueur.est_en_vie() and not self.adversaire.est_en_vie():
            print("Il y a eu une égalité.")
        elif not self.joueur.est_en_vie():
            print("L'adversaire a gagné.")
        elif not self.adversaire.est_en_vie():
            print("Le joueur a gagné.")
        else:
            print("La partie est terminée sans gagnant clair.")


def separateur(titre):
    """Affiche un en-tête encadré de '=' pour séparer les phases du jeu."""
    print(f"\n{'=' * 10} {titre} {'=' * 10}")


def afficher_etat(joueur, adversaire, canon):
    """Affiche les points de vie des deux camps et les balles restantes dans le canon."""
    print(f"Vie : vous {joueur.points_de_vie} | adversaire {adversaire.points_de_vie}")
    print(f"Canon : {canon.balles_reelles} réelle(s), {canon.balles_factices} factice(s)")


def pause():
    """Attend que le joueur appuie sur Entrée."""
    input("(Entrée pour continuer)")

if __name__ == "__main__":
    jeu = Jeu()
    jeu.demarrer_partie()