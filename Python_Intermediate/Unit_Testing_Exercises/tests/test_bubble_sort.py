import pytest
from my_module.bubble_sort import bubble_sort


def test_bubble_sort_small_list():
    # Arrange
    input_list = [18, -11, 68, 7, 32, 53, -2]
    expected_list = [-11, -2, 7, 18, 32, 53, 68]

    # Act
    result = bubble_sort(input_list)

    # Assert
    assert result == expected_list


def test_bubble_sort_large_list():
    # Arrange (150 elementos en orden descendente)
    input_list = list(range(150, 0, -1))
    expected_list = list(range(1, 151))

    # Act
    result = bubble_sort(input_list)

    # Assert
    assert len(result) > 100
    assert result == expected_list


def test_bubble_sort_empty_list():
    # Arrange
    input_list = []

    # Act
    result = bubble_sort(input_list)

    # Assert
    assert result == []


@pytest.mark.parametrize("invalid_input", ["not a list", 12345, {"a": 1}, (3, 1, 2), None])
def test_bubble_sort_invalid_parameter_raises_type_error(invalid_input):
    # Arrange / Act / Assert
    with pytest.raises(TypeError):
        bubble_sort(invalid_input)