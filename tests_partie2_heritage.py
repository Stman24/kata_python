import unittest

try:
    from exercices import Objet, Equipement, Consommable
except ImportError as e:
    print(f"\n⛔  Erreur d'importation : {e}")
    print("Vérifiez que les classes Equipement et Consommable existent dans exercices.py\n")
    raise


class TestPartie2Heritage(unittest.TestCase):

    def test_equipement_est_une_instance_de_objet(self):
        e = Equipement("épée en acier", 150, 20)
        self.assertIsInstance(e, Objet)

    def test_consommable_est_une_instance_de_objet(self):
        c = Consommable("potion de soin", 30, "soigne 50 PV")
        self.assertIsInstance(c, Objet)

    def test_equipement_attribut_nom(self):
        e = Equipement("épée en acier", 150, 20)
        self.assertEqual(e.nom, "épée en acier")

    def test_equipement_attribut_valeur(self):
        e = Equipement("épée en acier", 150, 20)
        self.assertEqual(e.valeur, 150)

    def test_equipement_attribut_bonus_attaque(self):
        e = Equipement("épée en acier", 150, 20)
        self.assertEqual(e.bonus_attaque, 20)

    def test_equipement_decrire(self):
        e = Equipement("épée en acier", 150, 20)
        self.assertEqual(
            e.decrire(),
            "Équipement: épée en acier, Valeur: 150 pièces d'or, Bonus: +20",
        )

    def test_consommable_attribut_nom(self):
        c = Consommable("potion de soin", 30, "soigne 50 PV")
        self.assertEqual(c.nom, "potion de soin")

    def test_consommable_attribut_valeur(self):
        c = Consommable("potion de soin", 30, "soigne 50 PV")
        self.assertEqual(c.valeur, 30)

    def test_consommable_attribut_effet(self):
        c = Consommable("potion de soin", 30, "soigne 50 PV")
        self.assertEqual(c.effet, "soigne 50 PV")

    def test_consommable_decrire(self):
        c = Consommable("potion de soin", 30, "soigne 50 PV")
        self.assertEqual(
            c.decrire(),
            "Consommable: potion de soin, Valeur: 30 pièces d'or, Effet: soigne 50 PV",
        )

    def test_equipement_herite_de_objet_pas_seulement_instance(self):
        self.assertTrue(issubclass(Equipement, Objet))

    def test_consommable_herite_de_objet_pas_seulement_instance(self):
        self.assertTrue(issubclass(Consommable, Objet))


if __name__ == "__main__":
    unittest.main(verbosity=2)
