import unittest

try:
    from exercices import Objet
except ImportError as e:
    print(f"\n⛔  Erreur d'importation : {e}")
    print("Vérifiez que la classe Objet existe dans exercices.py\n")
    raise


class TestPartie4Dunder(unittest.TestCase):

    def test_repr(self):
        o = Objet("épée", 5)
        self.assertEqual(
            repr(o), "Objet('épée', 5)",
            msg=(
                "❌ __repr__ ne retourne pas la bonne chaîne.\n"
                "   → Attendu : \"Objet('épée', 5)\"\n"
                "   Ajoutez dans Objet : def __repr__(self): return f\"Objet('{self.nom}', {self.valeur})\""
            ),
        )

    def test_repr_autre_objet(self):
        o = Objet("bouclier", 80)
        self.assertEqual(
            repr(o), "Objet('bouclier', 80)",
            msg=(
                "❌ __repr__ ne retourne pas la bonne chaîne pour Objet('bouclier', 80).\n"
                "   → Attendu : \"Objet('bouclier', 80)\"\n"
                "   Le format doit fonctionner pour n'importe quel nom et valeur."
            ),
        )

    def test_str_retourne_meme_chose_que_decrire(self):
        o = Objet("potion", 20)
        self.assertEqual(
            str(o), o.decrire(),
            msg=(
                "❌ __str__ doit retourner la même chose que decrire().\n"
                "   → Ajoutez dans Objet : def __str__(self): return self.decrire()"
            ),
        )

    def test_str_contenu(self):
        o = Objet("épée", 5)
        self.assertEqual(
            str(o), "Objet: épée, Valeur: 5 pièces d'or",
            msg=(
                "❌ __str__ ne retourne pas la bonne chaîne.\n"
                "   → Attendu : \"Objet: épée, Valeur: 5 pièces d'or\"\n"
                "   __str__ doit déléguer à decrire()."
            ),
        )

    def test_eq_deux_objets_identiques(self):
        o1 = Objet("épée", 5)
        o2 = Objet("épée", 5)
        self.assertEqual(
            o1, o2,
            msg=(
                "❌ Deux objets avec le même nom et la même valeur doivent être égaux.\n"
                "   → Ajoutez dans Objet :\n"
                "     def __eq__(self, other):\n"
                "         if not isinstance(other, Objet): return NotImplemented\n"
                "         return self.nom == other.nom and self.valeur == other.valeur"
            ),
        )

    def test_eq_noms_differents(self):
        o1 = Objet("épée", 5)
        o2 = Objet("bouclier", 5)
        self.assertNotEqual(
            o1, o2,
            msg=(
                "❌ Deux objets avec des noms différents ne doivent pas être égaux.\n"
                "   → __eq__ doit comparer à la fois le nom ET la valeur."
            ),
        )

    def test_eq_valeurs_differentes(self):
        o1 = Objet("épée", 5)
        o2 = Objet("épée", 10)
        self.assertNotEqual(
            o1, o2,
            msg=(
                "❌ Deux objets avec des valeurs différentes ne doivent pas être égaux.\n"
                "   → __eq__ doit comparer à la fois le nom ET la valeur."
            ),
        )

    def test_eq_non_objet(self):
        o = Objet("épée", 5)
        self.assertNotEqual(
            o, "épée",
            msg=(
                "❌ Un Objet ne doit pas être égal à une chaîne de caractères.\n"
                "   → Dans __eq__, retournez NotImplemented si other n'est pas une instance de Objet."
            ),
        )

    def test_lt_objet_moins_cher(self):
        o1 = Objet("caillou", 1)
        o2 = Objet("épée", 50)
        self.assertTrue(
            o1 < o2,
            msg=(
                "❌ Un objet moins cher doit être 'inférieur' à un objet plus cher.\n"
                "   → Ajoutez dans Objet :\n"
                "     def __lt__(self, other): return self.valeur < other.valeur"
            ),
        )

    def test_lt_objet_plus_cher(self):
        o1 = Objet("épée légendaire", 9000)
        o2 = Objet("potion", 10)
        self.assertFalse(
            o1 < o2,
            msg=(
                "❌ Un objet plus cher ne doit pas être 'inférieur' à un objet moins cher.\n"
                "   → __lt__ doit comparer self.valeur < other.valeur."
            ),
        )

    def test_lt_permet_tri_liste(self):
        inventaire = [Objet("épée", 50), Objet("potion", 10), Objet("bouclier", 80)]
        triee = sorted(inventaire)
        self.assertEqual(
            [o.valeur for o in triee], [10, 50, 80],
            msg=(
                "❌ sorted() sur une liste d'Objet ne produit pas le bon ordre.\n"
                "   → Le tri doit se faire par valeur croissante grâce à __lt__.\n"
                "   Attendu : [10, 50, 80]"
            ),
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
