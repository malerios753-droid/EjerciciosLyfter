"""
Ejercicios Extra de Análisis de Algoritmos - Big O Notation
Python Intermedio
"""


# ==============================================================================
# EJERCICIO 1: Suma de los primeros n números naturales
# ==============================================================================
# Complejidades:
# - manual_add: O(n) -> Tiempo Lineal (recorre un ciclo desde 1 hasta n).
# - add_formula: O(1) -> Tiempo Constante (usa una fórmula matemática directa).
#
# ¿Cuál usar si n = 1,000,000,000?
# Se debe usar `add_formula` porque realiza solo 3 operaciones aritméticas
# en microsegundos, mientras que `manual_add` haría mil millones de iteraciones.


def manual_add(number):
    result = 0                                                 # O(1)
    for i in range(1, number + 1):                             # O(n)
        result += i                                            # O(1)
    return result                                              # O(1)


def add_formula(number):
    return number * (number + 1) // 2                          # O(1)


# ==============================================================================
# EJERCICIO 2: Búsqueda Lineal vs. Búsqueda Binaria
# ==============================================================================
# Complejidades:
# - linear_search: O(n) -> Tiempo Lineal.
# - binary_search: O(log n) -> Tiempo Logarítmico (divide el rango a la mitad).
#
# ¿Cuándo conviene cada una?
# - linear_search: listas pequeñas, desordenadas o para una única búsqueda.
# - binary_search: listas grandes y previamente ordenadas con búsquedas frecuentes.
#
# ¿Qué pasa si la lista no está ordenada?
# - linear_search funciona sin problemas.
# - binary_search falla y puede devolver False aunque el elemento exista, ya que
#   descarta la mitad equivocada al comparar con el punto medio.


def linear_search(my_list, target):
    for item in my_list:                                       # O(n)
        if item == target:                                     # O(1)
            return True                                        # O(1)
    return False                                               # O(1)


def binary_search(my_list, target):
    low = 0                                                    # O(1)
    high = len(my_list) - 1                                    # O(1)
    while low <= high:                                         # O(log n)
        mid = (low + high) // 2                                # O(1)
        if my_list[mid] == target:                             # O(1)
            return True                                        # O(1)
        elif my_list[mid] < target:                            # O(1)
            low = mid + 1                                      # O(1)
        else:
            high = mid - 1                                     # O(1)
    return False                                               # O(1)


# ==============================================================================
# EJERCICIO 3: Pares de claves en un diccionario
# ==============================================================================
# Complejidad Temporal: O(n^2) -> Tiempo Cuadrático (dos ciclos anidados).
#
# ¿Cuánto dura con 1 millón de claves?
# Realizaría (1,000,000)^2 = 1,000,000,000,000 (10^12) iteraciones.
# Debido al costo de imprimir en consola (`print`), tardaría meses o incluso
# años en completar la ejecución; es inviable para ese volumen de datos.


def print_all_pairs(my_dict):
    for key1 in my_dict:                                       # O(n)
        for key2 in my_dict:                                   # O(n) -> anidado: O(n^2)
            print(f"{key1}-{key2}")                            # O(1)


# --- PRUEBAS ---
if __name__ == "__main__":
    print("=== 1. Suma de primeros n números ===")
    print("Manual (n=100):", manual_add(100))
    print("Fórmula (n=1,000,000,000):", add_formula(1_000_000_000))

    print("\n=== 2. Linear vs Binary Search ===")
    sorted_nums = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
    unsorted_nums = [56, 2, 91, 8, 23, 5]
    print("Linear (ordenada, busca 23):", linear_search(sorted_nums, 23))
    print("Binary (ordenada, busca 23):", binary_search(sorted_nums, 23))
    print("Binary (desordenada, busca 56 - falla):", binary_search(unsorted_nums, 56))

    print("\n=== 3. Print All Pairs (ejemplo pequeño) ===")
    sample_dict = {"a": 1, "b": 2, "c": 3}
    print_all_pairs(sample_dict)