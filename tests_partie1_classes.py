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
        self.assertTrue(
            hasattr(o, "nom"),
            msg=(
                "❌ L'attribut 'nom' est introuvable.\n"
                "   → L'attribut doit s'appeler exactement 'nom'.\n"
                "   Vérifiez que __init__ contient : self.nom = nom"
            ),
        )
        attendu = "épée rouillée"
        obtenu = o.nom
        self.assertEqual(
            obtenu, attendu,
            msg=(
                f"❌ o.nom est incorrect.\n"
                f"   Obtenu  : {obtenu!r}\n"
                f"   Attendu : {attendu!r}\n"
                f"   Vérifiez que __init__ assigne self.nom = nom (le 1er paramètre)."
            ),
        )

    def test_objet_attribut_valeur(self):
        o = Objet("épée rouillée", 5)
        self.assertTrue(
            hasattr(o, "valeur"),
            msg=(
                "❌ L'attribut 'valeur' est introuvable.\n"
                "   → L'attribut doit s'appeler exactement 'valeur'.\n"
                "   Vérifiez que __init__ contient : self.valeur = valeur"
            ),
        )
        attendu = 5
        obtenu = o.valeur
        self.assertEqual(
            obtenu, attendu,
            msg=(
                f"❌ o.valeur est incorrect.\n"
                f"   Obtenu  : {obtenu!r}\n"
                f"   Attendu : {attendu!r}\n"
                f"   Vérifiez que __init__ assigne self.valeur = valeur (le 2e paramètre)."
            ),
        )

    def test_decrire_normal(self):
        o = Objet("bouclier", 80)
        attendu = "Objet: bouclier, Valeur: 80 pièces d'or"
        obtenu = o.decrire()
        self.assertEqual(
            obtenu, attendu,
            msg=(
                f"❌ decrire() ne retourne pas la bonne chaîne.\n"
                f"   Obtenu  : {obtenu!r}\n"
                f"   Attendu : {attendu!r}\n"
                f"   Vérifiez la ponctuation, les espaces et le format exact."
            ),
        )

    def test_decrire_valeur_zero(self):
        o = Objet("pierre", 0)
        attendu = "Objet: pierre, Valeur: 0 pièces d'or"
        obtenu = o.decrire()
        self.assertEqual(
            obtenu, attendu,
            msg=(
                f"❌ decrire() ne gère pas correctement une valeur de 0.\n"
                f"   Obtenu  : {obtenu!r}\n"
                f"   Attendu : {attendu!r}\n"
                f"   La valeur 0 doit s'afficher comme les autres, pas être ignorée."
            ),
        )

    def test_decrire_grand_nom(self):
        o = Objet("épée légendaire des anciens", 9999)
        attendu = "Objet: épée légendaire des anciens, Valeur: 9999 pièces d'or"
        obtenu = o.decrire()
        self.assertEqual(
            obtenu, attendu,
            msg=(
                f"❌ decrire() échoue avec un nom long ou une grande valeur.\n"
                f"   Obtenu  : {obtenu!r}\n"
                f"   Attendu : {attendu!r}\n"
                f"   Le format doit fonctionner quelle que soit la longueur du nom ou la taille de la valeur."
            ),
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
