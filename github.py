# ---------------------------------------------------------------
# Name:        Ejercicio resuelto 2
# Purpose:     Ejercicio resuelto #2:
#              Conversión de temperaturas:
#              a.) Grados Celsius a Fahrenheit
#              b.) Grados Celsius a Kelvin
#              c.) Grados Kelvin a Fahrenheit
#              d.) Grados Kelvin a Celsius
#              e.) Grados Fahrenheit a Kelvin
#              f.) Grados Fahrenheit a Celsius
#
# Author:      calet santiago cantillo arcia
# Created:     14/05/2026
# ---------------------------------------------------------------

# PEP 8:
# ✔ Comentarios organizados y alineados.
# ✔ Uso correcto de líneas en blanco.
# ✔ Encabezado descriptivo del programa.
# ✔ Longitud de líneas controlada.
# ✔ Uso de nombres descriptivos en funciones y variables.


# Función para detener el programa
# PEP 8:
# ✔ Se dejan 2 líneas en blanco antes de funciones.
# ✔ Nombre de función en minúsculas.
def parar():
    """Pausa el programa hasta que el usuario presione ENTER."""
    input("Presione <ENTER> para continuar")


# Función para capturar la temperatura
# PEP 8:
# ✔ Uso de snake_case.
# ✔ Nombre descriptivo.
def capturar():
    """Captura una temperatura ingresada por el usuario."""
    try:
        temperatura = float(
            input("Por favor digite la temperatura: ")
        )

        # PEP 8:
        # ✔ Buena indentación de 4 espacios.
        # ✔ Línea dividida correctamente.
        # ✔ Código más legible.

        return temperatura

    except ValueError as error:
        # PEP 8:
        # ✔ Se captura una excepción específica.
        # ✔ Variable de excepción en minúsculas.
        print(f"Error: {error}")

        return 0


def celsius_fahrenheit(celsius):
    """Convierte grados Celsius a Fahrenheit."""

    # Fórmula:
    # F = (C × 9/5) + 32

    return (celsius * 9 / 5) + 32


def celsius_kelvin(celsius):
    """Convierte grados Celsius a Kelvin."""

    # Fórmula:
    # K = C + 273.15

    return celsius + 273.15


def kelvin_fahrenheit(kelvin):
    """Convierte grados Kelvin a Fahrenheit."""

    # Fórmula:
    # F = (K - 273.15) × 9/5 + 32

    return (kelvin - 273.15) * 9 / 5 + 32


def kelvin_celsius(kelvin):
    """Convierte grados Kelvin a Celsius."""

    # Fórmula:
    # C = K - 273.15

    return kelvin - 273.15


def fahrenheit_kelvin(fahrenheit):
    """Convierte grados Fahrenheit a Kelvin."""

    # Fórmula:
    # K = (F - 32) × 5/9 + 273.15

    return (fahrenheit - 32) * 5 / 9 + 273.15


def fahrenheit_celsius(fahrenheit):
    """Convierte grados Fahrenheit a Celsius."""

    # Fórmula:
    # C = (F - 32) × 5/9

    return (fahrenheit - 32) * 5 / 9


# PEP 8:
# ✔ Función principal llamada main().
# ✔ Organización correcta del flujo principal.
def main():
    """Función principal del programa."""

    try:
        continuar = True
        temperatura = 0

        # PEP 8:
        # ✔ Variables con nombres claros y descriptivos.
        # ✔ Uso correcto de espacios alrededor de operadores.

        while continuar:

            opcion = input(
                "Seleccione una opción:\n"
                "1 --> Capturar Temperatura\n"
                "2 --> Celsius a Fahrenheit\n"
                "3 --> Celsius a Kelvin\n"
                "4 --> Kelvin a Fahrenheit\n"
                "5 --> Kelvin a Celsius\n"
                "6 --> Fahrenheit a Kelvin\n"
                "7 --> Fahrenheit a Celsius\n"
                "0 --> Salir\n"
            )

            # PEP 8:
            # ✔ Uso correcto de indentación.
            # ✔ Comparaciones claras.
            # ✔ Estructura elif organizada.

            if opcion == "1":
                temperatura = capturar()

            elif opcion == "2":
                print(
                    f"{temperatura} °C = "
                    f"{celsius_fahrenheit(temperatura)} °F"
                )

                # PEP 8:
                # ✔ Uso correcto de f-strings.
                # ✔ División de líneas largas.

                parar()

            elif opcion == "3":
                print(
                    f"{temperatura} °C = "
                    f"{celsius_kelvin(temperatura)} °K"
                )

                parar()

            elif opcion == "4":
                print(
                    f"{temperatura} °K = "
                    f"{kelvin_fahrenheit(temperatura)} °F"
                )

                parar()

            elif opcion == "5":
                print(
                    f"{temperatura} °K = "
                    f"{kelvin_celsius(temperatura)} °C"
                )

                parar()

            elif opcion == "6":
                print(
                    f"{temperatura} °F = "
                    f"{fahrenheit_kelvin(temperatura)} °K"
                )

                parar()

            elif opcion == "7":
                print(
                    f"{temperatura} °F = "
                    f"{fahrenheit_celsius(temperatura)} °C"
                )

                parar()

            elif opcion == "0":
                print("Bye")
                continuar = False

            else:
                # PEP 8:
                # ✔ Mensajes claros para el usuario.
                print("Seleccione una opción válida")

    except Exception as error:
        # PEP 8:
        # ✔ Captura y manejo de errores.
        print(f"Error inesperado: {error}")


# PEP 8:
# ✔ Uso correcto del punto de entrada principal.
# ✔ Evita ejecución automática al importar el archivo.
if __name__ == "__main__":
    main()

