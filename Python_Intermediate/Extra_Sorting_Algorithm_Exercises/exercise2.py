def bubble_sort_steps(list_to_sort):
    n= len(list_to_sort)
    interations = 0
    swaps = 0

    for outer_index in range(n - 1):
        interations += 1
        has_made_changes = False

        for index in range(n - 1 - outer_index):
            current_element = list_to_sort[index]
            next_element = list_to_sort[index + 1]

            if current_element > next_element:
                list_to_sort[index] = next_element
                list_to_sort[index + 1] = current_element
                swaps += 1
                has_made_changes = True


        if not has_made_changes:
            break


    print(f"Lista ordenada: {list_to_sort}")
    print(f"Iteraciones: {interations}")
    print(f"Intercambios: {swaps}")
    return list_to_sort



if __name__ == "__main__":
    print("=== PRUEBA BUBBLE SORT STEPS ===")
    test_list = [5, 1, 4, 2, 8]
    bubble_sort_steps(test_list)

    print("\n--- Prueba lista invertida (peor caso) ---")
    reversed_list = [5, 4, 3, 2, 1]
    bubble_sort_steps(reversed_list)

    print("\n--- Prueba lista ya ordenada (mejor caso) ---")
    sorted_list = [1, 2, 3, 4, 5]
    bubble_sort_steps(sorted_list)