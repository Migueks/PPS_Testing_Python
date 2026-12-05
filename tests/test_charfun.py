"""
test_charfun.py
Pruebas unitarias de la función esPalindromo mediante unittest.

Comprueba el funcionamiento de la función ante cadenas válidas,
no palíndromas, caracteres especiales y entradas incorrectas.
"""

import unittest

from src.palindromo.charfun import esPalindromo


class TestEsPalindromo(unittest.TestCase):
    """Clase de pruebas unitarias de la función esPalindromo."""

    def test_palindromos(self):
        """Comprueba palabras y frases palíndromas."""

        casos = [
            "radar",
            "reconocer",
            "Anita lava la tina",
            "¿Somos o no somos?",
            "a",
            "12321",
            "A1b1a",
        ]

        for cadena in casos:
            with self.subTest(cadena=cadena):
                self.assertEqual(esPalindromo(cadena), True)

    def test_no_palindromos(self):
        """Comprueba cadenas que no son palíndromas."""

        casos = [
            "hola",
            "Python",
            "Esto no es un palíndromo",
            "ab",
            "12345",
            "A1b2a",
        ]

        for cadena in casos:
            with self.subTest(cadena=cadena):
                self.assertEqual(esPalindromo(cadena), False)

    def test_tildes_y_dieresis(self):
        """Comprueba la normalización de caracteres especiales."""

        casos = [
            "Ána",
            "Dábale arroz a la zorra el abad",
            "¿Acaso hubo búhos acá?",
            "Übu",
            "a\u0301na",
        ]

        for cadena in casos:
            with self.subTest(cadena=cadena):
                self.assertEqual(esPalindromo(cadena), True)

    def test_cadenas_vacias(self):
        """Comprueba cadenas sin caracteres alfanuméricos."""

        casos = [
            "",
            "   ",
            "!!!",
            " ¿? ",
        ]

        for cadena in casos:
            with self.subTest(cadena=cadena):
                self.assertEqual(esPalindromo(cadena), False)

    def test_tipos_incorrectos(self):
        """Comprueba entradas que no son cadenas de texto."""

        casos = [
            None,
            123,
            3.14,
            True,
            ["a", "b", "a"],
            {"a": 1},
            b"radar",
        ]

        for cadena in casos:
            with self.subTest(cadena=cadena):
                self.assertEqual(esPalindromo(cadena), False)


# Permitir la ejecución directa de las pruebas unitarias.
if __name__ == "__main__":
    unittest.main()