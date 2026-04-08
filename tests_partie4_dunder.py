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
        attendu = "Objet('épée', 5)"
        obtenu = repr(o)
        self.assertEqual(
            obtenu, attendu,
            msg=(
                f"❌ __repr__ ne retourne pas la bonne chaîne.\n"
                f"   Obtenu  : {obtenu!r}\n"
                f"   Attendu : {attendu!r}\n"
                f"   Ajoutez : def __repr__(self): return f\"Objet('{{self.nom}}', {{self.valeur}})\""
            ),
        )

    def test_repr_autre_objet(self):
        o = Objet("bouclier", 80)
        attendu = "Objet('bouclier', 80)"
        obtenu = repr(o)
        self.assertEqual(
            obtenu, attendu,
            msg=(
                f"❌ __repr__ retourne une mauvaise chaîne.\n"
                f"   Obtenu  : {obtenu!r}\n"
                f"   Attendu : {attendu!r}\n"
                f"   Le format doit fonctionner pour n'importe quel nom et valeur."
            ),
        )

    def test_str_retourne_meme_chose_que_decrire(self):
        o = Objet("potion", 20)
        obtenu_str = str(o)
        obtenu_decrire = o.decrire()
        self.assertEqual(
            obtenu_str, obtenu_decrire,
            msg=(
                f"❌ __str__ doit retourner la même chose que decrire().\n"
                f"   str(o)    : {obtenu_str!r}\n"
                f"   decrire() : {obtenu_decrire!r}\n"
                f"   Ajoutez : def __str__(self): return self.decrire()"
            ),
        )

    def test_str_contenu(self):
        o = Objet("épée", 5)
        attendu = "Objet: épée, Valeur: 5 pièces d'or"
        obtenu = str(o)
        self.assertEqual(
            obtenu, attendu,
            msg=(
                f"❌ __str__ ne retourne pas la bonne chaîne.\n"
                f"   Obtenu  : {obtenu!r}\n"
                f"   Attendu : {attendu!r}\n"
                f"   __str__ doit déléguer à decrire()."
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
                f"   caillou (valeur=1) < épée (valeur=50) devrait être True.\n"
                "   → Ajoutez : def __lt__(self, other): return self.valeur < other.valeur"
            ),
        )

    def test_lt_objet_plus_cher(self):
        o1 = Objet("épée légendaire", 9000)
        o2 = Objet("potion", 10)
        self.assertFalse(
            o1 < o2,
            msg=(
                "❌ Un objet plus cher ne doit pas être 'inférieur' à un objet moins cher.\n"
                f"   épée légendaire (valeur=9000) < potion (valeur=10) devrait être False.\n"
                "   → __lt__ doit comparer self.valeur < other.valeur."
            ),
        )

    def test_lt_permet_tri_liste(self):
        inventaire = [Objet("épée", 50), Objet("potion", 10), Objet("bouclier", 80)]
        triee = sorted(inventaire)
        obtenu = [o.valeur for o in triee]
        attendu = [10, 50, 80]
        self.assertEqual(
            obtenu, attendu,
            msg=(
                f"❌ sorted() sur une liste d'Objet ne produit pas le bon ordre.\n"
                f"   Obtenu  : {obtenu}\n"
                f"   Attendu : {attendu}\n"
                f"   Le tri doit se faire par valeur croissante grâce à __lt__."
            ),
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
