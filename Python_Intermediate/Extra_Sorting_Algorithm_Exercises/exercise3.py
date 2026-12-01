def bubble_sort(list_to_sort):
    n = len(list_to_sort)

    for outer_index in range(n - 1):
        has_made_changes = False

        for index in range(n - 1 - outer_index):
            current_element = list_to_sort[index]
            next_element = list_to_sort[index + 1]

            if current_element > next_element:
                list_to_sort[index] = next_element
                list_to_sort[index + 1] = current_element
                has_made_changes = True

        if not has_made_changes:
            return list_to_sort

    return list_to_sort

def validated_bubble_sort(list_to_sort):
    if not isinstance(list_to_sort, list):
        return "Error: La entrada debe ser una lista"

    if len(list_to_sort) == 0:
        return "Error: La lista está vacía"

    for item in list_to_sort:
        if not isinstance(item, (int, float)) or isinstance(item, bool):
            return "Error: La lista contiene elementos no numéricos"

    return bubble_sort(list_to_sort)



if __name__ == "__main__":
    print("=== PRUEBA VALIDATED BUBBLE SORT ===")
    print("Caso con texto:", validated_bubble_sort([5, "hola", 2]))
    print("Caso lista vacía:", validated_bubble_sort([]))
    print("Caso con booleano:", validated_bubble_sort([3, True, 1]))
    print("Caso válido (enteros y decimales):", validated_bubble_sort([5, 2.5, -1, 10, 0]))