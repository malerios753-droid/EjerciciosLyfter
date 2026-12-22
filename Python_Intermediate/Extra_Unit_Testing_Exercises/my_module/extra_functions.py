# ==============================================================================
# EJERCICIO 1: 3 funciones que operan con números
# ==============================================================================
def add_numbers(number1, number2):
    return number1 + number2


def calculate_average(numbers_list):
    if not numbers_list:
        raise ValueError("La lista no puede estar vacía")
    return sum(numbers_list) / len(numbers_list)


def celsius_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32


# ==============================================================================
# EJERCICIO 2: Función divide con manejo de errores
# ==============================================================================
def divide(number1, number2):
    if number2 == 0:
        raise ValueError("No se puede dividir por cero")
    return number1 / number2


# ==============================================================================
# EJERCICIO 3: Función read_lines para leer un archivo
# ==============================================================================
def read_lines(path):
    with open(path, "r") as f:
        return f.readlines()