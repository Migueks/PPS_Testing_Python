# PPS_Testing_Python

Actividad de evaluación sobre Testing en Python.
Módulo de Puesta en Producción Segura.

## Descripción

Proyecto desarrollado en Python para comprobar si una cadena
de texto es palíndroma mediante la función esPalindromo.

Se han desarrollado pruebas unitarias con unittest para detectar
los errores del código original, corregirlos y comprobar el
correcto funcionamiento del programa.

## Funcionalidades

- Comprobación de palabras y frases palíndromas.
- Tratamiento de mayúsculas y minúsculas.
- Normalización de tildes y diéresis.
- Eliminación de espacios y signos de puntuación.
- Validación de tipos de datos incorrectos y cadenas vacías.
- Ejecución continua hasta introducir la palabra salir.
- Pruebas unitarias parametrizadas mediante subTest.

## Herramientas utilizadas

- Kali Linux.
- Python 3.13.12.
- pip 26.1.1.
- Git 2.53.0.
- Visual Studio Code 1.149.0.
- unittest.
- unicodedata.

## Estructura del proyecto

```text
PPS_Testing_Python/
├── src/
│   ├── __init__.py
│   ├── main.py
│   └── palindromo/
│       ├── __init__.py
│       └── charfun.py
├── tests/
│   ├── __init__.py
│   └── test_charfun.py
├── .venv/
├── .gitignore
├── requirements.txt
└── README.md
```

## Instalación y configuración

Clonar el repositorio:

```bash
git clone https://github.com/Migueks/PPS_Testing_Python.git
cd PPS_Testing_Python
```

Crear y activar el entorno virtual en Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Instalar las dependencias:

```bash
python -m pip install -r requirements.txt
```

El proyecto no requiere dependencias externas, ya que unittest
y unicodedata forman parte de la biblioteca estándar de Python.

El entorno virtual .venv no se incluye en GitHub y debe
crearse en cada equipo para garantizar su compatibilidad.

## Ejecución del programa

Desde el directorio principal del proyecto:

```bash
python -m src.main
```

Introducir una frase para comprobar si es palíndroma.
Para finalizar el programa, escribir salir.

## Ejecución de las pruebas unitarias

```bash
python -m unittest tests.test_charfun -v
```

## Resultados de las pruebas

Se han desarrollado 29 casos de comprobación distribuidos
en cinco métodos de prueba.

| Resultado | Ejecución inicial | Ejecución final |
|---|---:|---:|
| Métodos de prueba | 5 | 5 |
| Casos de comprobación | 29 | 29 |
| Casos superados | 14 | 29 |
| Fallos | 10 | 0 |
| Errores | 5 | 0 |
| Porcentaje de éxito | 48,28 % | 100 % |

Tras corregir los errores del código original, todos los casos
de prueba se han superado satisfactoriamente.

## Buenas prácticas aplicadas

- Organización modular del código.
- Separación del código fuente y las pruebas.
- Validación de datos de entrada.
- Comentarios y documentación de funciones.
- Parametrización de las pruebas unitarias.
- Utilización de un entorno virtual.
- Control de versiones mediante Git y GitHub.

## Autor

Miguel López-Herrero López.

Código original de charfun.py facilitado por
Gregorio Coronado Morón.