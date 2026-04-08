import unittest

try:
    from exercices import Objet
except ImportError as e:
    print(f"\n⛔  Erreur d'importation : {e}")
    print("Vérifiez que la classe Objet existe dans exercices.py\n")
    raise


class TestPartie1Classes(unittest.TestCase):

    def test_objet_attribut_nom(self):
        o = Objet("épée rouillée", 5)
        self.assertEqual(
            o.nom,
            "épée rouillée",
            msg=(
                "❌ L'attribut 'nom' est incorrect.\n"
                "   → Objet('épée rouillée', 5).nom doit valoir 'épée rouillée'.\n"
                "   Vérifiez que __init__ assigne bien self.nom = nom."
            ),
        )

    def test_objet_attribut_valeur(self):
        o = Objet("épée rouillée", 5)
        self.assertEqual(
            o.valeur,
            5,
            msg=(
                "❌ L'attribut 'valeur' est incorrect.\n"
                "   → Objet('épée rouillée', 5).valeur doit valoir 5.\n"
                "   Vérifiez que __init__ assigne bien self.valeur = valeur."
            ),
        )

    def test_decrire_normal(self):
        o = Objet("bouclier", 80)
        self.assertEqual(
            o.decrire(),
            "Objet: bouclier, Valeur: 80 pièces d'or",
            msg=(
                "❌ La méthode decrire() ne retourne pas la bonne chaîne.\n"
                "   → Attendu : \"Objet: bouclier, Valeur: 80 pièces d'or\"\n"
                "   Vérifiez la ponctuation, les espaces et le format exact."
            ),
        )

    def test_decrire_valeur_zero(self):
        o = Objet("pierre", 0)
        self.assertEqual(
            o.decrire(),
            "Objet: pierre, Valeur: 0 pièces d'or",
            msg=(
                "❌ La méthode decrire() ne gère pas correctement une valeur de 0.\n"
                "   → Attendu : \"Objet: pierre, Valeur: 0 pièces d'or\"\n"
                "   La valeur 0 doit s'afficher comme les autres, pas être ignorée."
            ),
        )

    def test_decrire_grand_nom(self):
        o = Objet("épée légendaire des anciens", 9999)
        self.assertEqual(
            o.decrire(),
            "Objet: épée légendaire des anciens, Valeur: 9999 pièces d'or",
            msg=(
                "❌ La méthode decrire() échoue avec un nom long ou une grande valeur.\n"
                "   → Attendu : \"Objet: épée légendaire des anciens, Valeur: 9999 pièces d'or\"\n"
                "   Le format doit fonctionner quelle que soit la longueur du nom ou la taille de la valeur."
            ),
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
