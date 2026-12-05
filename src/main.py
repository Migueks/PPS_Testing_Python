"""
main.py
Programa principal encargado de solicitar frases
al usuario y comprobar si son palíndromas.
"""

from src.palindromo.charfun import esPalindromo


def main():
    """Gestiona la interacción continua con el usuario."""

    # Solicitar frases repetidamente hasta finalizar.
    while True:
        frase = input(
            "Introduce una frase (o escribe 'salir' para terminar): "
        )

        # Comprobar si el usuario desea finalizar el programa.
        if frase.strip().casefold() == "salir":
            print("Programa finalizado.")
            break

        # Comprobar si la frase introducida es palíndroma.
        if esPalindromo(frase):
            print("La frase es palíndroma.")
        else:
            print("La frase no es palíndroma.")


# Ejecutar el programa únicamente cuando se inicia directamente.
if __name__ == "__main__":
    main()