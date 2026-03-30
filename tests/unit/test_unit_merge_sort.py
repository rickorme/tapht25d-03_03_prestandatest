import pytest

from src.algorithms.merge_sort import merge_sort, merge
from src.algorithms.insertion_sort import generate_list

@pytest.mark.unit
@pytest.mark.merge
def test_merge__empty_lists():

    # Test with empty lists
    left = []
    right = []
    assert merge(left, right) == []


@pytest.mark.unit
@pytest.mark.merge
def test_merge_sort__single_element_list():

    # Test with single element lists
    left = [2]
    right = [1]
    assert merge(left, right) == [1,2]


@pytest.mark.unit
@pytest.mark.merge
def test_merge_sort__already_sorted_list():
    
    # Test with already sorted lists
    left = [2,4,6,8,10]
    right = [1,3,5,7,9]
    assert merge(left, right) == [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]


@pytest.mark.unit
@pytest.mark.merge
def test_merge_sort__already_reverse_sorted_list():
    
    # Test with reverse sorted lists
    left = [10, 8, 6, 4, 2]
    right = [9, 7, 5, 3, 1]
    assert merge(left, right) == [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]


@pytest.mark.unit
@pytest.mark.merge
def test_merge_sort__empty_list():

    # Test with an empty list
    assert merge_sort([]) == []


@pytest.mark.unit
@pytest.mark.merge
def test_merge_sort__single_element_list():

    # Test with a single element
    assert merge_sort([1]) == [1]


@pytest.mark.unit
@pytest.mark.merge
def test_merge_sort__already_sorted_list():
    # Test with already sorted list
    assert merge_sort([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]


@pytest.mark.unit
@pytest.mark.merge
def test_merge_sort__already_reverse_sorted_list():
    # Test with reverse sorted list
    assert merge_sort([10, 8, 6, 4, 2, 0]) == [0, 2, 4, 6, 8, 10]


@pytest.mark.unit
@pytest.mark.merge
def test_merge_sort__random_list():
    # Test with random list
    random_list = generate_list(100)
    sorted_list = sorted(random_list)
    assert merge_sort(random_list) == sorted_list