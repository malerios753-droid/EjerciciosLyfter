from my_module.basic_functions import (
    count_upper_and_lower,
    get_prime_numbers,
    reverse_string,
    sort_hyphenated_words,
    sum_numbers,
)


# --- EJERCICIO 3: sum_numbers (3 casos de éxito) ---
def test_sum_numbers_positive_integers():
    # Arrange
    numbers = [4, 6, 2, 29]
    # Act
    result = sum_numbers(numbers)
    # Assert
    assert result == 41


def test_sum_numbers_with_negative_numbers():
    # Arrange
    numbers = [-10, 5, -3, 8]
    # Act
    result = sum_numbers(numbers)
    # Assert
    assert result == 0


def test_sum_numbers_empty_list():
    # Arrange
    numbers = []
    # Act
    result = sum_numbers(numbers)
    # Assert
    assert result == 0


# --- EJERCICIO 4: reverse_string (3 casos de éxito) ---
def test_reverse_string_phrase():
    # Arrange
    text = "Hola mundo"
    # Act
    result = reverse_string(text)
    # Assert
    assert result == "odnum aloH"


def test_reverse_string_single_word():
    # Arrange
    text = "Python"
    # Act
    result = reverse_string(text)
    # Assert
    assert result == "nohtyP"


def test_reverse_string_palindrome():
    # Arrange
    text = "reconocer"
    # Act
    result = reverse_string(text)
    # Assert
    assert result == "reconocer"


# --- EJERCICIO 5: count_upper_and_lower (3 casos de éxito) ---
def test_count_upper_and_lower_mixed_phrase():
    # Arrange
    text = "I love Nación Sushi"
    # Act
    upper, lower = count_upper_and_lower(text)
    # Assert
    assert upper == 3
    assert lower == 13


def test_count_upper_and_lower_all_uppercase():
    # Arrange
    text = "PYTHON"
    # Act
    upper, lower = count_upper_and_lower(text)
    # Assert
    assert upper == 6
    assert lower == 0


def test_count_upper_and_lower_with_numbers_and_symbols():
    # Arrange
    text = "Code & Chill 2026!"
    # Act
    upper, lower = count_upper_and_lower(text)
    # Assert
    assert upper == 2
    assert lower == 7


# --- EJERCICIO 6: sort_hyphenated_words (3 casos de éxito) ---
def test_sort_hyphenated_words_standard():
    # Arrange
    text = "python-variable-funcion-computadora-monitor"
    # Act
    result = sort_hyphenated_words(text)
    # Assert
    assert result == "computadora-funcion-monitor-python-variable"


def test_sort_hyphenated_words_colors():
    # Arrange
    text = "rojo-azul-verde-amarillo"
    # Act
    result = sort_hyphenated_words(text)
    # Assert
    assert result == "amarillo-azul-rojo-verde"


def test_sort_hyphenated_words_single_word():
    # Arrange
    text = "algoritmo"
    # Act
    result = sort_hyphenated_words(text)
    # Assert
    assert result == "algoritmo"


# --- EJERCICIO 7: get_prime_numbers (3 casos de éxito) ---
def test_get_prime_numbers_mixed_list():
    # Arrange
    numbers = [1, 4, 6, 7, 13, 9, 67]
    # Act
    result = get_prime_numbers(numbers)
    # Assert
    assert result == [7, 13, 67]


def test_get_prime_numbers_no_primes():
    # Arrange
    numbers = [0, 1, 4, 6, 8, 9, 10]
    # Act
    result = get_prime_numbers(numbers)
    # Assert
    assert result == []


def test_get_prime_numbers_with_negatives_and_two():
    # Arrange
    numbers = [-5, -2, 2, 3, 11, 15, 17]
    # Act
    result = get_prime_numbers(numbers)
    # Assert
    assert result == [2, 3, 11, 17]