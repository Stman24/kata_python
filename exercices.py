# =============================================================
#  KATA PYTHON — Inventaire de personnage RPG
#  Complétez chaque classe / fonction en remplaçant les `pass`
#  ⚠  Les noms des classes et des méthodes doivent être exactement
#     ceux indiqués dans l'énoncé, sinon les tests échoueront.
#  Lancez `python tests.py` pour valider vos réponses.
# =============================================================


# =============================================================
# PARTIE 1 : Classes
# =============================================================
# ÉNONCÉ :
#   Créez la classe Objet représentant un objet dans l'inventaire
#   d'un personnage RPG.
#
#   __init__(self, nom, valeur) :
#     - self.nom    ← le nom de l'objet (str)
#     - self.valeur ← sa valeur en pièces d'or (int)
#
#   decrire(self) :
#     - retourne une chaîne au format exact :
#       "Objet: <nom>, Valeur: <valeur> pièces d'or"
#
#   Exemple :
#     o = Objet("épée rouillée", 5)
#     o.nom     →  "épée rouillée"
#     o.valeur  →  5
#     o.decrire()  →  "Objet: épée rouillée, Valeur: 5 pièces d'or"

class Objet:
    pass  # ← à compléter


# =============================================================
# PARTIE 2 : Héritage
# =============================================================
# ÉNONCÉ :
#   CODE FOURNI : la classe Objet (définie en Partie 1).
#
#   Créez deux spécialisations d'Objet : Equipement et Consommable.
#   Un équipement apporte un bonus d'attaque, tandis qu'un consommable
#   produit un effet particulier (ex. soins). Chaque sous-classe doit
#   surcharger decrire() pour refléter ses propriétés supplémentaires.
#
#   Exemples :
#     e = Equipement("épée en acier", 150, 20)
#     e.decrire()  →  "Équipement: épée en acier, Valeur: 150 pièces d'or, Bonus: +20"
#
#     c = Consommable("potion de soin", 30, "soigne 50 PV")
#     c.decrire()  →  "Consommable: potion de soin, Valeur: 30 pièces d'or, Effet: soigne 50 PV"

class Equipement(Objet):
    pass  # ← à compléter


class Consommable(Objet):
    pass  # ← à compléter


# =============================================================
# PARTIE 3 : Exceptions
# =============================================================
# ÉNONCÉ :
#   Dans un jeu RPG, la valeur d'un objet ne peut pas être négative
#   ni dépasser 10 000 pièces d'or. Créez une exception personnalisée
#   ValeurInvalideError et une fonction verifier_valeur(valeur) qui
#   la lève avec un message approprié si la valeur est hors limites,
#   ou retourne True si elle est valide.
#
#   Exemples :
#     verifier_valeur(100)    →  True
#     verifier_valeur(-5)     →  lève ValeurInvalideError
#     verifier_valeur(99999)  →  lève ValeurInvalideError

class ValeurInvalideError(Exception):
    pass  # ← à compléter


def verifier_valeur(valeur):
    pass  # ← à compléter


# =============================================================
# PARTIE 4 : Méthodes spéciales (Dunder methods)
# =============================================================
# ÉNONCÉ :
#   CODE FOURNI : la classe Objet (définie en Partie 1).
#
#   Enrichissez la classe Objet avec des méthodes spéciales pour
#   qu'elle s'intègre naturellement dans Python : représentation
#   officielle (__repr__), affichage lisible (__str__), égalité
#   entre deux objets (__eq__) et comparaison par valeur (__lt__)
#   pour permettre le tri d'un inventaire.
#
#   Exemples :
#     repr(Objet("épée", 5))  →  "Objet('épée', 5)"
#     str(Objet("épée", 5))   →  "Objet: épée, Valeur: 5 pièces d'or"


# =============================================================
# PARTIE 5 : Récursivité
# =============================================================
# ÉNONCÉ :
#   Implantez les deux fonctions ci-dessous en utilisant la récursivité.
#   L'utilisation de boucles for ou while est INTERDITE.
#
#   valeur_totale(inventaire) calcule la valeur cumulée de tous les
#   objets d'un inventaire. trouver_objet(inventaire, nom) retourne
#   le premier objet correspondant au nom donné, ou None s'il est absent.
#
#   Exemples :
#     inv = [Objet("épée", 50), Objet("bouclier", 80), Objet("potion", 20)]
#     valeur_totale(inv)              →  150
#     trouver_objet(inv, "bouclier")  →  l'objet bouclier
#     trouver_objet(inv, "arc")       →  None

def valeur_totale(inventaire):
    pass  # ← à compléter


def trouver_objet(inventaire, nom):
    pass  # ← à compléter
