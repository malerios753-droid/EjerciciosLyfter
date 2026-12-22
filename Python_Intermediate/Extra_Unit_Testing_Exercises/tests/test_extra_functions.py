import unittest
from unittest.mock import mock_open, patch

from my_module.extra_functions import (
    add_numbers,
    calculate_average,
    celsius_to_fahrenheit,
    divide,
    read_lines,
)


# ==============================================================================
# EJERCICIO 1: Clase de pruebas con 3 funciones numéricas
# ==============================================================================
class TestNumberOperations(unittest.TestCase):
    # --- 1. add_numbers ---
    def test_add_positive_numbers(self):
        # Arrange / Act / Assert
        self.assertEqual(add_numbers(10, 5), 15)

    def test_add_negative_numbers(self):
        self.assertEqual(add_numbers(-10, -5), -15)

    def test_add_zeros(self):
        self.assertEqual(add_numbers(0, 0), 0)

    # --- 2. calculate_average ---
    def test_average_positive_numbers(self):
        self.assertEqual(calculate_average([10, 20, 30]), 20.0)

    def test_average_negative_numbers(self):
        self.assertEqual(calculate_average([-10, -20, -30]), -20.0)

    def test_average_zeros(self):
        self.assertEqual(calculate_average([0, 0, 0]), 0.0)

    # --- 3. celsius_to_fahrenheit ---
    def test_celsius_to_fahrenheit_positive(self):
        self.assertEqual(celsius_to_fahrenheit(100), 212.0)

    def test_celsius_to_fahrenheit_negative(self):
        self.assertEqual(celsius_to_fahrenheit(-40), -40.0)

    def test_celsius_to_fahrenheit_zero(self):
        self.assertEqual(celsius_to_fahrenheit(0), 32.0)


# ==============================================================================
# EJERCICIO 2: Pruebas para divide
# ==============================================================================
class TestDivide(unittest.TestCase):
    def test_divide_returns_expected_float(self):
        # Arrange / Act
        result = divide(10, 2)
        # Assert
        self.assertEqual(result, 5.0)

    def test_divide_by_zero_raises_value_error(self):
        with self.assertRaises(ValueError):
            divide(10, 0)

    def test_divide_with_string_raises_type_error(self):
        with self.assertRaises(TypeError):
            divide("10", 2)


# ==============================================================================
# EJERCICIO 3: Pruebas para read_lines usando unittest.mock
# ==============================================================================
class TestReadLines(unittest.TestCase):
    def test_read_lines_returns_mocked_content(self):
        # Arrange: simulamos el contenido de un archivo sin crearlo en disco
        fake_content = "linea 1\nlinea 2\nlinea 3\n"
        expected_lines = ["linea 1\n", "linea 2\n", "linea 3\n"]

        with patch("builtins.open", mock_open(read_data=fake_content)) as mocked_file:
            # Act
            result = read_lines("archivo_falso.txt")

            # Assert
            self.assertEqual(result, expected_lines)
            mocked_file.assert_called_once_with("archivo_falso.txt", "r")

    def test_read_lines_raises_file_not_found_error(self):
        # Arrange: simulamos que open lanza FileNotFoundError
        with patch("builtins.open", side_effect=FileNotFoundError):
            # Act & Assert
            with self.assertRaises(FileNotFoundError):
                read_lines("no_existe.txt")


if __name__ == "__main__":
    unittest.main()