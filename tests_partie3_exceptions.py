import unittest

try:
    from exercices import ValeurInvalideError, verifier_valeur
except ImportError as e:
    print(f"\n⛔  Erreur d'importation : {e}")
    print("Vérifiez que ValeurInvalideError et verifier_valeur existent dans exercices.py\n")
    raise


class TestPartie3Exceptions(unittest.TestCase):

    def test_valeur_invalide_error_est_une_exception(self):
        self.assertTrue(
            issubclass(ValeurInvalideError, Exception),
            msg=(
                "❌ ValeurInvalideError n'hérite pas de Exception.\n"
                "   → Écrivez : class ValeurInvalideError(Exception):"
            ),
        )

    def test_verifier_valeur_retourne_true_pour_valeur_valide(self):
        self.assertTrue(
            verifier_valeur(100),
            msg=(
                "❌ verifier_valeur(100) doit retourner True.\n"
                "   → 100 est une valeur valide (entre 0 et 10000 inclus).\n"
                "   Vérifiez que la fonction retourne bien True quand la valeur est dans les limites."
            ),
        )

    def test_verifier_valeur_retourne_true_pour_zero(self):
        self.assertTrue(
            verifier_valeur(0),
            msg=(
                "❌ verifier_valeur(0) doit retourner True.\n"
                "   → 0 est une valeur valide. La borne inférieure est 0 inclus, pas 1."
            ),
        )

    def test_verifier_valeur_retourne_true_pour_valeur_max(self):
        self.assertTrue(
            verifier_valeur(10000),
            msg=(
                "❌ verifier_valeur(10000) doit retourner True.\n"
                "   → 10000 est la valeur maximale autorisée (incluse).\n"
                "   Utilisez valeur <= 10000, pas valeur < 10000."
            ),
        )

    def test_verifier_valeur_leve_exception_pour_valeur_negative(self):
        with self.assertRaises(
            ValeurInvalideError,
            msg=(
                "❌ verifier_valeur(-1) doit lever ValeurInvalideError.\n"
                "   → Les valeurs négatives ne sont pas autorisées.\n"
                "   Ajoutez : if valeur < 0: raise ValeurInvalideError(...)"
            ),
        ):
            verifier_valeur(-1)

    def test_verifier_valeur_leve_exception_pour_valeur_tres_negative(self):
        with self.assertRaises(
            ValeurInvalideError,
            msg=(
                "❌ verifier_valeur(-9999) doit lever ValeurInvalideError.\n"
                "   → Toute valeur négative doit être rejetée."
            ),
        ):
            verifier_valeur(-9999)

    def test_verifier_valeur_leve_exception_pour_valeur_trop_grande(self):
        with self.assertRaises(
            ValeurInvalideError,
            msg=(
                "❌ verifier_valeur(10001) doit lever ValeurInvalideError.\n"
                "   → La valeur maximale est 10000. Tout ce qui dépasse doit être rejeté.\n"
                "   Ajoutez : if valeur > 10000: raise ValeurInvalideError(...)"
            ),
        ):
            verifier_valeur(10001)

    def test_verifier_valeur_leve_exception_pour_valeur_tres_grande(self):
        with self.assertRaises(
            ValeurInvalideError,
            msg=(
                "❌ verifier_valeur(99999) doit lever ValeurInvalideError.\n"
                "   → Toute valeur supérieure à 10000 doit être rejetée."
            ),
        ):
            verifier_valeur(99999)

    def test_message_valeur_negative(self):
        with self.assertRaises(ValeurInvalideError) as ctx:
            verifier_valeur(-5)
        self.assertIn(
            "négative", str(ctx.exception),
            msg=(
                "❌ Le message de l'exception pour une valeur négative doit contenir le mot 'négative'.\n"
                "   → Ex : raise ValeurInvalideError(\"La valeur ne peut pas être négative\")"
            ),
        )

    def test_message_valeur_trop_grande(self):
        with self.assertRaises(ValeurInvalideError) as ctx:
            verifier_valeur(10001)
        self.assertIn(
            "10000", str(ctx.exception),
            msg=(
                "❌ Le message de l'exception pour une valeur trop grande doit mentionner '10000'.\n"
                "   → Ex : raise ValeurInvalideError(\"La valeur ne peut pas dépasser 10000\")"
            ),
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
