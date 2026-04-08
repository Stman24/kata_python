import unittest

try:
    from exercices import ValeurInvalideError, verifier_valeur
except ImportError as e:
    print(f"\n⛔  Erreur d'importation : {e}")
    print("Vérifiez que ValeurInvalideError et verifier_valeur existent dans exercices.py\n")
    raise


class TestPartie3Exceptions(unittest.TestCase):

    def test_valeur_invalide_error_est_une_exception(self):
        self.assertTrue(issubclass(ValeurInvalideError, Exception))

    def test_verifier_valeur_retourne_true_pour_valeur_valide(self):
        self.assertTrue(verifier_valeur(100))

    def test_verifier_valeur_retourne_true_pour_zero(self):
        self.assertTrue(verifier_valeur(0))

    def test_verifier_valeur_retourne_true_pour_valeur_max(self):
        self.assertTrue(verifier_valeur(10000))

    def test_verifier_valeur_leve_exception_pour_valeur_negative(self):
        with self.assertRaises(ValeurInvalideError):
            verifier_valeur(-1)

    def test_verifier_valeur_leve_exception_pour_valeur_tres_negative(self):
        with self.assertRaises(ValeurInvalideError):
            verifier_valeur(-9999)

    def test_verifier_valeur_leve_exception_pour_valeur_trop_grande(self):
        with self.assertRaises(ValeurInvalideError):
            verifier_valeur(10001)

    def test_verifier_valeur_leve_exception_pour_valeur_tres_grande(self):
        with self.assertRaises(ValeurInvalideError):
            verifier_valeur(99999)

    def test_message_valeur_negative(self):
        with self.assertRaises(ValeurInvalideError) as ctx:
            verifier_valeur(-5)
        self.assertIn("négative", str(ctx.exception))

    def test_message_valeur_trop_grande(self):
        with self.assertRaises(ValeurInvalideError) as ctx:
            verifier_valeur(10001)
        self.assertIn("10000", str(ctx.exception))


if __name__ == "__main__":
    unittest.main(verbosity=2)
