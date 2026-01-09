from django.test import TestCase
from web.calculs import calcular_edat

class CalculadoraTests(TestCase):
    def test_calcul_edat_correcte(self):
        """
        El test comprova si algú nascut el 2000, l'any 2024 té 24 anys.
        """
        resultat = calcular_edat(2024, 2000)
        esperat = 24
        # Això farà fallar el test si resultat no és 24
        self.assertEqual(resultat, esperat, f"Error! Esperavem 24 però ha sortit {resultat}")
