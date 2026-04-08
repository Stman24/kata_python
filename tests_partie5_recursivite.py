import unittest

try:
    from exercices import Objet, Equipement, Consommable, valeur_totale, trouver_objet
except ImportError as e:
    print(f"\n⛔  Erreur d'importation : {e}")
    print("Vérifiez que valeur_totale et trouver_objet existent dans exercices.py\n")
    raise


class TestPartie5Recursivite(unittest.TestCase):

    def test_valeur_totale_inventaire_vide(self):
        self.assertEqual(
            valeur_totale([]), 0,
            msg=(
                "❌ valeur_totale([]) doit retourner 0.\n"
                "   → C'est le cas de base de la récursion : une liste vide vaut 0.\n"
                "   Ajoutez : if not inventaire: return 0"
            ),
        )

    def test_valeur_totale_un_objet(self):
        self.assertEqual(
            valeur_totale([Objet("épée", 50)]), 50,
            msg=(
                "❌ valeur_totale avec un seul objet doit retourner sa valeur.\n"
                "   → valeur_totale([Objet('épée', 50)]) doit valoir 50."
            ),
        )

    def test_valeur_totale_plusieurs_objets(self):
        inv = [Objet("épée", 50), Objet("bouclier", 80), Objet("potion", 20)]
        self.assertEqual(
            valeur_totale(inv), 150,
            msg=(
                "❌ valeur_totale ne calcule pas correctement la somme.\n"
                "   → Attendu : 50 + 80 + 20 = 150\n"
                "   Le schéma récursif : inventaire[0].valeur + valeur_totale(inventaire[1:])"
            ),
        )

    def test_valeur_totale_avec_sous_classes(self):
        inv = [
            Equipement("épée en acier", 150, 20),
            Consommable("potion de soin", 30, "soigne 50 PV"),
        ]
        self.assertEqual(
            valeur_totale(inv), 180,
            msg=(
                "❌ valeur_totale doit aussi fonctionner avec Equipement et Consommable.\n"
                "   → Attendu : 150 + 30 = 180\n"
                "   Vérifiez que vous accédez bien à objet.valeur (hérité de Objet)."
            ),
        )

    def test_valeur_totale_valeurs_zero(self):
        inv = [Objet("caillou", 0), Objet("bâton", 0)]
        self.assertEqual(
            valeur_totale(inv), 0,
            msg=(
                "❌ valeur_totale doit retourner 0 quand tous les objets valent 0.\n"
                "   → Ne confondez pas un inventaire vide (cas de base) et des objets de valeur 0."
            ),
        )

    def test_trouver_objet_trouve(self):
        inv = [Objet("épée", 50), Objet("bouclier", 80), Objet("potion", 20)]
        resultat = trouver_objet(inv, "bouclier")
        self.assertIsNotNone(
            resultat,
            msg=(
                "❌ trouver_objet doit retourner l'objet quand il existe dans la liste.\n"
                "   → trouver_objet(inv, 'bouclier') ne doit pas retourner None.\n"
                "   Comparez objet.nom == nom pour trouver le bon objet."
            ),
        )
        self.assertEqual(
            resultat.nom, "bouclier",
            msg=(
                "❌ trouver_objet a retourné le mauvais objet.\n"
                "   → L'objet retourné doit avoir nom == 'bouclier'."
            ),
        )

    def test_trouver_objet_absent(self):
        inv = [Objet("épée", 50), Objet("bouclier", 80)]
        self.assertIsNone(
            trouver_objet(inv, "arc"),
            msg=(
                "❌ trouver_objet doit retourner None quand l'objet est absent.\n"
                "   → C'est le cas de base : si la liste est vide, retournez None."
            ),
        )

    def test_trouver_objet_inventaire_vide(self):
        self.assertIsNone(
            trouver_objet([], "épée"),
            msg=(
                "❌ trouver_objet([]) doit retourner None.\n"
                "   → Cas de base : if not inventaire: return None"
            ),
        )

    def test_trouver_objet_retourne_premier(self):
        o1 = Objet("potion", 10)
        o2 = Objet("potion", 99)
        resultat = trouver_objet([o1, o2], "potion")
        self.assertEqual(
            resultat.valeur, 10,
            msg=(
                "❌ trouver_objet doit retourner le PREMIER objet correspondant.\n"
                "   → Deux objets ont le nom 'potion' ; le premier a valeur=10, le second valeur=99.\n"
                "   Vérifiez inventaire[0] en premier avant d'appeler récursivement sur inventaire[1:]."
            ),
        )

    def test_trouver_objet_retourne_instance_objet(self):
        inv = [Objet("épée", 50)]
        resultat = trouver_objet(inv, "épée")
        self.assertIsInstance(
            resultat, Objet,
            msg=(
                "❌ trouver_objet doit retourner l'instance Objet, pas son nom ou sa valeur.\n"
                "   → Retournez directement l'objet : return inventaire[0]"
            ),
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
