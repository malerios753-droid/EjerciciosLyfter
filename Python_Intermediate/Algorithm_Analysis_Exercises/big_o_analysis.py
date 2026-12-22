"""
Ejercicios de Análisis de Algoritmos - Big O Notation
Python Intermedio
"""


# ==============================================================================
# EJERCICIO 1: Análisis Big O de bubble_sort
# ==============================================================================
# Complejidad Temporal Total (Peor Caso): O(n^2) - Tiempo Cuadrático
#
# Explicación:
# Aunque el ciclo interno resta `outer_index` y existe una optimización de
# salida temprana (`if not has_made_changes`), Big O siempre evalúa el peor
# escenario posible (por ejemplo, una lista completamente invertida).
# Como existen dos ciclos anidados que dependen del tamaño de entrada `n`, el
# número total de comparaciones crece proporcionalmente a n * n = n^2.


def bubble_sort(list_to_sort):
    n = len(list_to_sort)                                      # O(1)

    for outer_index in range(n - 1):                           # O(n)
        has_made_changes = False                               # O(1)

        for index in range(n - 1 - outer_index):               # O(n) -> anidado: O(n^2)
            current_element = list_to_sort[index]              # O(1)
            next_element = list_to_sort[index + 1]             # O(1)

            if current_element > next_element:                 # O(1)
                list_to_sort[index] = next_element             # O(1)
                list_to_sort[index + 1] = current_element      # O(1)
                has_made_changes = True                        # O(1)

        if not has_made_changes:                               # O(1)
            return list_to_sort                                # O(1)

    return list_to_sort                                        # O(1)


# ==============================================================================
# EJERCICIO 2: Análisis Big O de los Algoritmos Dados
# ==============================================================================


# 1. print_numbers_times_2
# Complejidad Temporal Total: O(n) - Tiempo Lineal
# Explicación: Hay un único ciclo que recorre cada elemento de `numbers_list`
# una sola vez. El tiempo de ejecución crece de forma lineal según el tamaño `n`.
def print_numbers_times_2(numbers_list):
    for number in numbers_list:                                # O(n)
        print(number * 2)                                      # O(1)


# 2. check_if_lists_have_an_equal
# Complejidad Temporal Total: O(n * m), o O(n^2) si ambas listas tienen tamaño n
# Explicación: En el peor escenario posible, NO hay ningún elemento igual en
# ambas listas, por lo que la función nunca hace un `return True` temprano y
# revisa todas las combinaciones posibles mediante dos ciclos anidados.
def check_if_lists_have_an_equal(list_a, list_b):
    for element_a in list_a:                                   # O(n)
        for element_b in list_b:                               # O(m) -> anidado: O(n * m) / O(n^2)
            if element_a == element_b:                         # O(1)
                return True                                    # O(1)
    return False                                               # O(1)


# 3. print_10_or_less_elements
# Complejidad Temporal Total: O(1) - Tiempo Constante
# Explicación: Aunque existe un ciclo `for`, la función `min(list_len, 10)` pone
# un límite máximo fijo de 10 iteraciones. Incluso si la lista tiene 1,000,000
# de elementos, solo correrá 10 veces, por lo que el tiempo no crece con el input.
def print_10_or_less_elements(list_to_print):
    list_len = len(list_to_print)                              # O(1)
    for index in range(min(list_len, 10)):                     # O(1)
        print(list_to_print[index])                            # O(1)


# 4. generate_list_trios
# Complejidad Temporal Total: O(n * m * k), o O(n^3) si las tres listas miden n
# Explicación: Existen tres ciclos anidados. Por cada elemento de `list_a`,
# recorre toda `list_b`, y por cada pareja recorre todos los elementos de `list_c`.
def generate_list_trios(list_a, list_b, list_c):
    result_list = []                                           # O(1)
    for element_a in list_a:                                   # O(n)
        for element_b in list_b:                               # O(m) -> O(n^2)
            for element_c in list_c:                           # O(k) -> O(n^3)
                result_list.append(f"{element_a} {element_b} {element_c}")  # O(1)
    return result_list                                         # O(1)


# --- PRUEBAS ---
if __name__ == "__main__":
    print("=== 1. bubble_sort [O(n^2)] ===")
    sample_numbers = [64, 34, 25, 12, 22, 11, 90]
    print("Ordenada:", bubble_sort(sample_numbers))

    print("\n=== 2.1 print_numbers_times_2 [O(n)] ===")
    print_numbers_times_2([1, 2, 3])

    print("\n=== 2.2 check_if_lists_have_an_equal [O(n * m) / O(n^2)] ===")
    print("Tiene iguales (peor caso - False):", check_if_lists_have_an_equal([1, 2, 3], [4, 5, 6]))
    print("Tiene iguales (True):", check_if_lists_have_an_equal([1, 2, 3], [3, 4, 5]))

    print("\n=== 2.3 print_10_or_less_elements [O(1)] ===")
    print_10_or_less_elements(list(range(1, 25)))

    print("\n=== 2.4 generate_list_trios [O(n^3)] ===")
    trios = generate_list_trios(["A", "B"], ["1", "2"], ["X", "Y"])
    print("Tríos:", trios)