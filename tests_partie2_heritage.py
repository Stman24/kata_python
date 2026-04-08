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
        self.assertIsInstance(
            e, Objet,
            msg=(
                "❌ Equipement n'est pas une instance de Objet.\n"
                "   → Equipement doit hériter de Objet : class Equipement(Objet):"
            ),
        )

    def test_consommable_est_une_instance_de_objet(self):
        c = Consommable("potion de soin", 30, "soigne 50 PV")
        self.assertIsInstance(
            c, Objet,
            msg=(
                "❌ Consommable n'est pas une instance de Objet.\n"
                "   → Consommable doit hériter de Objet : class Consommable(Objet):"
            ),
        )

    def test_equipement_attribut_nom(self):
        e = Equipement("épée en acier", 150, 20)
        self.assertTrue(
            hasattr(e, "nom"),
            msg=(
                "❌ L'attribut 'nom' est introuvable sur Equipement.\n"
                "   → Appelez super().__init__(nom, valeur) dans __init__ de Equipement."
            ),
        )
        attendu = "épée en acier"
        obtenu = e.nom
        self.assertEqual(
            obtenu, attendu,
            msg=(
                f"❌ Equipement.nom est incorrect.\n"
                f"   Obtenu  : {obtenu!r}\n"
                f"   Attendu : {attendu!r}"
            ),
        )

    def test_equipement_attribut_valeur(self):
        e = Equipement("épée en acier", 150, 20)
        self.assertTrue(
            hasattr(e, "valeur"),
            msg=(
                "❌ L'attribut 'valeur' est introuvable sur Equipement.\n"
                "   → Appelez super().__init__(nom, valeur) dans __init__ de Equipement."
            ),
        )
        attendu = 150
        obtenu = e.valeur
        self.assertEqual(
            obtenu, attendu,
            msg=(
                f"❌ Equipement.valeur est incorrect.\n"
                f"   Obtenu  : {obtenu!r}\n"
                f"   Attendu : {attendu!r}"
            ),
        )

    def test_equipement_attribut_bonus_attaque(self):
        e = Equipement("épée en acier", 150, 20)
        self.assertTrue(
            hasattr(e, "bonus_attaque"),
            msg=(
                "❌ L'attribut 'bonus_attaque' est introuvable sur Equipement.\n"
                "   → L'attribut doit s'appeler exactement 'bonus_attaque'.\n"
                "   Ajoutez self.bonus_attaque = bonus_attaque dans __init__."
            ),
        )
        attendu = 20
        obtenu = e.bonus_attaque
        self.assertEqual(
            obtenu, attendu,
            msg=(
                f"❌ Equipement.bonus_attaque est incorrect.\n"
                f"   Obtenu  : {obtenu!r}\n"
                f"   Attendu : {attendu!r}"
            ),
        )

    def test_equipement_decrire(self):
        e = Equipement("épée en acier", 150, 20)
        attendu = "Équipement: épée en acier, Valeur: 150 pièces d'or, Bonus: +20"
        obtenu = e.decrire()
        self.assertEqual(
            obtenu, attendu,
            msg=(
                f"❌ Equipement.decrire() retourne une mauvaise chaîne.\n"
                f"   Obtenu  : {obtenu!r}\n"
                f"   Attendu : {attendu!r}\n"
                f"   Attention : 'Équipement' prend un accent, et le bonus s'affiche avec '+' devant."
            ),
        )

    def test_consommable_attribut_nom(self):
        c = Consommable("potion de soin", 30, "soigne 50 PV")
        self.assertTrue(
            hasattr(c, "nom"),
            msg=(
                "❌ L'attribut 'nom' est introuvable sur Consommable.\n"
                "   → Appelez super().__init__(nom, valeur) dans __init__ de Consommable."
            ),
        )
        attendu = "potion de soin"
        obtenu = c.nom
        self.assertEqual(
            obtenu, attendu,
            msg=(
                f"❌ Consommable.nom est incorrect.\n"
                f"   Obtenu  : {obtenu!r}\n"
                f"   Attendu : {attendu!r}"
            ),
        )

    def test_consommable_attribut_valeur(self):
        c = Consommable("potion de soin", 30, "soigne 50 PV")
        self.assertTrue(
            hasattr(c, "valeur"),
            msg=(
                "❌ L'attribut 'valeur' est introuvable sur Consommable.\n"
                "   → Appelez super().__init__(nom, valeur) dans __init__ de Consommable."
            ),
        )
        attendu = 30
        obtenu = c.valeur
        self.assertEqual(
            obtenu, attendu,
            msg=(
                f"❌ Consommable.valeur est incorrect.\n"
                f"   Obtenu  : {obtenu!r}\n"
                f"   Attendu : {attendu!r}"
            ),
        )

    def test_consommable_attribut_effet(self):
        c = Consommable("potion de soin", 30, "soigne 50 PV")
        self.assertTrue(
            hasattr(c, "effet"),
            msg=(
                "❌ L'attribut 'effet' est introuvable sur Consommable.\n"
                "   → L'attribut doit s'appeler exactement 'effet'.\n"
                "   Ajoutez self.effet = effet dans __init__."
            ),
        )
        attendu = "soigne 50 PV"
        obtenu = c.effet
        self.assertEqual(
            obtenu, attendu,
            msg=(
                f"❌ Consommable.effet est incorrect.\n"
                f"   Obtenu  : {obtenu!r}\n"
                f"   Attendu : {attendu!r}"
            ),
        )

    def test_consommable_decrire(self):
        c = Consommable("potion de soin", 30, "soigne 50 PV")
        attendu = "Consommable: potion de soin, Valeur: 30 pièces d'or, Effet: soigne 50 PV"
        obtenu = c.decrire()
        self.assertEqual(
            obtenu, attendu,
            msg=(
                f"❌ Consommable.decrire() retourne une mauvaise chaîne.\n"
                f"   Obtenu  : {obtenu!r}\n"
                f"   Attendu : {attendu!r}\n"
                f"   Vérifiez la ponctuation et les espaces."
            ),
        )

    def test_equipement_herite_de_objet_pas_seulement_instance(self):
        self.assertTrue(
            issubclass(Equipement, Objet),
            msg=(
                "❌ Equipement ne déclare pas Objet comme classe parente.\n"
                "   → Écrivez : class Equipement(Objet):"
            ),
        )

    def test_consommable_herite_de_objet_pas_seulement_instance(self):
        self.assertTrue(
            issubclass(Consommable, Objet),
            msg=(
                "❌ Consommable ne déclare pas Objet comme classe parente.\n"
                "   → Écrivez : class Consommable(Objet):"
            ),
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
