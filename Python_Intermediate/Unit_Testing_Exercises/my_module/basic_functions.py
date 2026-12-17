# Ejercicio 3: Suma de todos los números de una lista
def sum_numbers(numbers_list):
    total = 0
    for number in numbers_list:
        total += number
    return total


# Ejercicio 4: Invertir un string
def reverse_string(text):
    reversed_text = ""
    for index in range(len(text) - 1, -1, -1):
        reversed_text += text[index]
    return reversed_text


# Ejercicio 5: Contar mayúsculas y minúsculas en un string
def count_upper_and_lower(text):
    upper_count = 0
    lower_count = 0
    for char in text:
        if char.isupper():
            upper_count += 1
        elif char.islower():
            lower_count += 1
    return upper_count, lower_count


# Ejercicio 6: Ordenar palabras separadas por guiones alfabéticamente
def sort_hyphenated_words(text):
    words_list = text.split("-")
    words_list.sort()
    return "-".join(words_list)


# Ejercicio 7: Filtrar números primos de una lista
def is_prime(number):
    if number <= 1:
        return False
    for divisor in range(2, int(number**0.5) + 1):
        if number % divisor == 0:
            return False
    return True


def get_prime_numbers(numbers_list):
    primes = []
    for number in numbers_list:
        if is_prime(number):
            primes.append(number)
    return primes