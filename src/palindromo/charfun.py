"""
charfun.py
Módulo encargado de comprobar si una cadena es palíndroma.

Código original: Gregorio Coronado Morón.
Versión corregida y mejorada mediante pruebas unitarias.
"""

import unicodedata


def esPalindromo(cadena):
    """
    Comprueba si una cadena de texto es palíndroma.
    Ignora mayúsculas, espacios, puntuación y tildes.
    Devuelve False ante entradas incorrectas o vacías.
    """

    # Comprobar que el dato recibido es una cadena de texto.
    if not isinstance(cadena, str):
        return False

    # Normalizar las mayúsculas y minúsculas.
    cadena = cadena.casefold()

    # Separar los caracteres de sus marcas diacríticas.
    cadena = unicodedata.normalize("NFD", cadena)

    # Conservar únicamente los caracteres alfanuméricos.
    cadena_limpia = ''.join(
        char for char in cadena if char.isalnum()
    )

    # Rechazar cadenas sin contenido alfanumérico.
    if not cadena_limpia:
        return False

    # Comparar la cadena limpia con su reverso.
    return cadena_limpia == cadena_limpia[::-1]