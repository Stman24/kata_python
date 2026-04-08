import unittest

try:
    from exercices import Objet, Equipement, Consommable, valeur_totale, trouver_objet
except ImportError as e:
    print(f"\n⛔  Erreur d'importation : {e}")
    print("Vérifiez que valeur_totale et trouver_objet existent dans exercices.py\n")
    raise


class TestPartie5Recursivite(unittest.TestCase):

    def test_valeur_totale_inventaire_vide(self):
        self.assertEqual(valeur_totale([]), 0)

    def test_valeur_totale_un_objet(self):
        self.assertEqual(valeur_totale([Objet("épée", 50)]), 50)

    def test_valeur_totale_plusieurs_objets(self):
        inv = [Objet("épée", 50), Objet("bouclier", 80), Objet("potion", 20)]
        self.assertEqual(valeur_totale(inv), 150)

    def test_valeur_totale_avec_sous_classes(self):
        inv = [
            Equipement("épée en acier", 150, 20),
            Consommable("potion de soin", 30, "soigne 50 PV"),
        ]
        self.assertEqual(valeur_totale(inv), 180)

    def test_valeur_totale_valeurs_zero(self):
        inv = [Objet("caillou", 0), Objet("bâton", 0)]
        self.assertEqual(valeur_totale(inv), 0)

    def test_trouver_objet_trouve(self):
        inv = [Objet("épée", 50), Objet("bouclier", 80), Objet("potion", 20)]
        resultat = trouver_objet(inv, "bouclier")
        self.assertIsNotNone(resultat)
        self.assertEqual(resultat.nom, "bouclier")

    def test_trouver_objet_absent(self):
        inv = [Objet("épée", 50), Objet("bouclier", 80)]
        self.assertIsNone(trouver_objet(inv, "arc"))

    def test_trouver_objet_inventaire_vide(self):
        self.assertIsNone(trouver_objet([], "épée"))

    def test_trouver_objet_retourne_premier(self):
        o1 = Objet("potion", 10)
        o2 = Objet("potion", 99)
        resultat = trouver_objet([o1, o2], "potion")
        self.assertEqual(resultat.valeur, 10)

    def test_trouver_objet_retourne_instance_objet(self):
        inv = [Objet("épée", 50)]
        resultat = trouver_objet(inv, "épée")
        self.assertIsInstance(resultat, Objet)


if __name__ == "__main__":
    unittest.main(verbosity=2)
