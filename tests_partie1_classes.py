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
        self.assertEqual(o.nom, "épée rouillée")

    def test_objet_attribut_valeur(self):
        o = Objet("épée rouillée", 5)
        self.assertEqual(o.valeur, 5)

    def test_decrire_normal(self):
        o = Objet("bouclier", 80)
        self.assertEqual(o.decrire(), "Objet: bouclier, Valeur: 80 pièces d'or")

    def test_decrire_valeur_zero(self):
        o = Objet("pierre", 0)
        self.assertEqual(o.decrire(), "Objet: pierre, Valeur: 0 pièces d'or")

    def test_decrire_grand_nom(self):
        o = Objet("épée légendaire des anciens", 9999)
        self.assertEqual(
            o.decrire(),
            "Objet: épée légendaire des anciens, Valeur: 9999 pièces d'or",
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
