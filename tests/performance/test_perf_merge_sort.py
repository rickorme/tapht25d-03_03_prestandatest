import pytest

from src.algorithms.insertion_sort import generate_list
from src.algorithms.merge_sort import merge_sort


@pytest.mark.performance
@pytest.mark.merge
@pytest.mark.parametrize("size", [500, 1000, 2000, 3000, 4000, 5000, 10000, 20000, 30000, 40000, 50000])
def test_merge_sort_perf(benchmark, size):
    ''' 
    Run the benchmark test for all sizes specified in the parameterize decorator.
    First generate the list of the specified size using the generate_list function.
    Next run the benchmark
    '''
    random_list = generate_list(size)
    benchmark.pedantic(merge_sort, args=(random_list,), rounds=5)