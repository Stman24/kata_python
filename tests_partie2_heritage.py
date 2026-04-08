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
        self.assertEqual(
            e.nom, "épée en acier",
            msg=(
                "❌ Equipement.nom a une mauvaise valeur.\n"
                "   → Equipement('épée en acier', 150, 20).nom doit valoir 'épée en acier'."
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
        self.assertEqual(
            e.valeur, 150,
            msg=(
                "❌ Equipement.valeur a une mauvaise valeur.\n"
                "   → Equipement('épée en acier', 150, 20).valeur doit valoir 150."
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
        self.assertEqual(
            e.bonus_attaque, 20,
            msg=(
                "❌ Equipement.bonus_attaque a une mauvaise valeur.\n"
                "   → Equipement('épée en acier', 150, 20).bonus_attaque doit valoir 20."
            ),
        )

    def test_equipement_decrire(self):
        e = Equipement("épée en acier", 150, 20)
        self.assertEqual(
            e.decrire(),
            "Équipement: épée en acier, Valeur: 150 pièces d'or, Bonus: +20",
            msg=(
                "❌ Equipement.decrire() ne retourne pas la bonne chaîne.\n"
                "   → Attendu : \"Équipement: épée en acier, Valeur: 150 pièces d'or, Bonus: +20\"\n"
                "   Attention : 'Équipement' prend un accent, et le bonus s'affiche avec un '+' devant."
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
        self.assertEqual(
            c.nom, "potion de soin",
            msg=(
                "❌ Consommable.nom a une mauvaise valeur.\n"
                "   → Consommable('potion de soin', 30, 'soigne 50 PV').nom doit valoir 'potion de soin'."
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
        self.assertEqual(
            c.valeur, 30,
            msg=(
                "❌ Consommable.valeur a une mauvaise valeur.\n"
                "   → Consommable('potion de soin', 30, 'soigne 50 PV').valeur doit valoir 30."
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
        self.assertEqual(
            c.effet, "soigne 50 PV",
            msg=(
                "❌ Consommable.effet a une mauvaise valeur.\n"
                "   → Consommable('potion de soin', 30, 'soigne 50 PV').effet doit valoir 'soigne 50 PV'."
            ),
        )

    def test_consommable_decrire(self):
        c = Consommable("potion de soin", 30, "soigne 50 PV")
        self.assertEqual(
            c.decrire(),
            "Consommable: potion de soin, Valeur: 30 pièces d'or, Effet: soigne 50 PV",
            msg=(
                "❌ Consommable.decrire() ne retourne pas la bonne chaîne.\n"
                "   → Attendu : \"Consommable: potion de soin, Valeur: 30 pièces d'or, Effet: soigne 50 PV\"\n"
                "   Vérifiez la ponctuation et les espaces."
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
