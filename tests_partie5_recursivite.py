import unittest

try:
    from exercices import Objet, Equipement, Consommable, valeur_totale, trouver_objet
except ImportError as e:
    print(f"\n⛔  Erreur d'importation : {e}")
    print("Vérifiez que valeur_totale et trouver_objet existent dans exercices.py\n")
    raise


class TestPartie5Recursivite(unittest.TestCase):

    def test_valeur_totale_inventaire_vide(self):
        obtenu = valeur_totale([])
        self.assertEqual(
            obtenu, 0,
            msg=(
                f"❌ valeur_totale([]) doit retourner 0.\n"
                f"   Obtenu  : {obtenu!r}\n"
                f"   Attendu : 0\n"
                f"   C'est le cas de base : if not inventaire: return 0"
            ),
        )

    def test_valeur_totale_un_objet(self):
        obtenu = valeur_totale([Objet("épée", 50)])
        self.assertEqual(
            obtenu, 50,
            msg=(
                f"❌ valeur_totale avec un seul objet doit retourner sa valeur.\n"
                f"   Obtenu  : {obtenu!r}\n"
                f"   Attendu : 50"
            ),
        )

    def test_valeur_totale_plusieurs_objets(self):
        inv = [Objet("épée", 50), Objet("bouclier", 80), Objet("potion", 20)]
        obtenu = valeur_totale(inv)
        self.assertEqual(
            obtenu, 150,
            msg=(
                f"❌ valeur_totale ne calcule pas correctement la somme.\n"
                f"   Obtenu  : {obtenu!r}\n"
                f"   Attendu : 150  (50 + 80 + 20)\n"
                f"   Schéma récursif : inventaire[0].valeur + valeur_totale(inventaire[1:])"
            ),
        )

    def test_valeur_totale_avec_sous_classes(self):
        inv = [
            Equipement("épée en acier", 150, 20),
            Consommable("potion de soin", 30, "soigne 50 PV"),
        ]
        obtenu = valeur_totale(inv)
        self.assertEqual(
            obtenu, 180,
            msg=(
                f"❌ valeur_totale doit aussi fonctionner avec Equipement et Consommable.\n"
                f"   Obtenu  : {obtenu!r}\n"
                f"   Attendu : 180  (150 + 30)\n"
                f"   Vérifiez que vous accédez bien à objet.valeur (hérité de Objet)."
            ),
        )

    def test_valeur_totale_valeurs_zero(self):
        inv = [Objet("caillou", 0), Objet("bâton", 0)]
        obtenu = valeur_totale(inv)
        self.assertEqual(
            obtenu, 0,
            msg=(
                f"❌ valeur_totale doit retourner 0 quand tous les objets valent 0.\n"
                f"   Obtenu  : {obtenu!r}\n"
                f"   Attendu : 0\n"
                f"   Ne confondez pas un inventaire vide et des objets de valeur 0."
            ),
        )

    def test_trouver_objet_trouve(self):
        inv = [Objet("épée", 50), Objet("bouclier", 80), Objet("potion", 20)]
        resultat = trouver_objet(inv, "bouclier")
        self.assertIsNotNone(
            resultat,
            msg=(
                "❌ trouver_objet doit retourner l'objet quand il existe.\n"
                "   Obtenu  : None\n"
                "   Attendu : l'objet 'bouclier'\n"
                "   Comparez inventaire[0].nom == nom pour trouver le bon objet."
            ),
        )
        obtenu_nom = resultat.nom
        self.assertEqual(
            obtenu_nom, "bouclier",
            msg=(
                f"❌ trouver_objet a retourné le mauvais objet.\n"
                f"   Obtenu  : objet avec nom={obtenu_nom!r}\n"
                f"   Attendu : objet avec nom='bouclier'"
            ),
        )

    def test_trouver_objet_absent(self):
        inv = [Objet("épée", 50), Objet("bouclier", 80)]
        obtenu = trouver_objet(inv, "arc")
        self.assertIsNone(
            obtenu,
            msg=(
                f"❌ trouver_objet doit retourner None quand l'objet est absent.\n"
                f"   Obtenu  : {obtenu!r}\n"
                f"   Attendu : None\n"
                f"   Cas de base : si la liste est vide, retournez None."
            ),
        )

    def test_trouver_objet_inventaire_vide(self):
        obtenu = trouver_objet([], "épée")
        self.assertIsNone(
            obtenu,
            msg=(
                f"❌ trouver_objet([]) doit retourner None.\n"
                f"   Obtenu  : {obtenu!r}\n"
                f"   Attendu : None\n"
                f"   Cas de base : if not inventaire: return None"
            ),
        )

    def test_trouver_objet_retourne_premier(self):
        o1 = Objet("potion", 10)
        o2 = Objet("potion", 99)
        resultat = trouver_objet([o1, o2], "potion")
        obtenu = resultat.valeur
        self.assertEqual(
            obtenu, 10,
            msg=(
                f"❌ trouver_objet doit retourner le PREMIER objet correspondant.\n"
                f"   Obtenu  : objet avec valeur={obtenu!r}\n"
                f"   Attendu : objet avec valeur=10\n"
                f"   Vérifiez inventaire[0] en premier avant d'appeler récursivement sur inventaire[1:]."
            ),
        )

    def test_trouver_objet_retourne_instance_objet(self):
        inv = [Objet("épée", 50)]
        resultat = trouver_objet(inv, "épée")
        self.assertIsInstance(
            resultat, Objet,
            msg=(
                f"❌ trouver_objet doit retourner l'instance Objet, pas son nom ou sa valeur.\n"
                f"   Obtenu  : {resultat!r}\n"
                f"   Attendu : une instance de Objet\n"
                f"   Retournez directement l'objet : return inventaire[0]"
            ),
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
