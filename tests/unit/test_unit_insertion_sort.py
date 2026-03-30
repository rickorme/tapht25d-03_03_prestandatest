import pytest

from src.algorithms.insertion_sort import insertion_sort, generate_list

@pytest.mark.unit
@pytest.mark.insertion
def test_insertion_sort__empty_list():

    # Test with an empty list
    assert insertion_sort([]) == []


@pytest.mark.unit
@pytest.mark.insertion
def test_insertion_sort__single_element_list():

    # Test with a single element
    assert insertion_sort([1]) == [1]


@pytest.mark.unit
@pytest.mark.insertion
def test_insertion_sort__already_sorted_list():
    # Test with already sorted list
    assert insertion_sort([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]


@pytest.mark.unit
@pytest.mark.insertion
def test_insertion_sort__already_reverse_sorted_list():
    # Test with reverse sorted list
    assert insertion_sort([10, 8, 6, 4, 2, 0]) == [0, 2, 4, 6, 8, 10]


@pytest.mark.unit
@pytest.mark.insertion
def test_insertion_sort__random_list():
    # Test with random list
    random_list = generate_list(100)
    sorted_list = sorted(random_list)
    assert insertion_sort(random_list) == sorted_list