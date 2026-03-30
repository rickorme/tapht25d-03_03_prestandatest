import pytest

from src.algorithms.insertion_sort import insertion_sort, generate_list


@pytest.mark.performance
@pytest.mark.insertion
@pytest.mark.parametrize("size", [500, 1000, 2000, 3000, 4000, 5000, 10000, 20000, 30000, 40000, 50000])
def test_insertion_sort_perf(benchmark, size):
    ''' 
    Run the benchmark test for all sizes specified in the parameterize decorator.
    First generate the list of the specified size using the generate_list function.
    Next run the benchmark
    '''
    random_list = generate_list(size)
    benchmark.pedantic(insertion_sort, args=(random_list,), rounds=5)



# @pytest.mark.performance
# def test_insertion_sort__list_100_perf(benchmark):
    
#     # Generate a random list of 100 elements
#     list_100 = generate_list(100)
#     # Benchmark the insertion_sort function with the generated list
#     benchmark(insertion_sort, list_100)



# @pytest.mark.performance
# def test_insertion_sort__list_1000_perf(benchmark):
    
#     # Generate a random list of 1000 elements
#     list_1000 = generate_list(1000)
#     # Benchmark the insertion_sort function with the generated list
#     benchmark(insertion_sort, list_1000)    


# @pytest.mark.performance
# def test_insertion_sort__list_2000_perf(benchmark):
    
#     # Generate a random list of 2000 elements
#     list_2000 = generate_list(2000)
#     # Benchmark the insertion_sort function with the generated list
#     benchmark(insertion_sort, list_2000)    

# @pytest.mark.performance
# def test_insertion_sort__list_2500_perf(benchmark):
    
#     # Generate a random list of 2500 elements
#     list_2500 = generate_list(2500)
#     # Benchmark the insertion_sort function with the generated list
#     benchmark(insertion_sort, list_2500)     

# @pytest.mark.performance
# def test_insertion_sort__list_2700_perf(benchmark):
    
#     # Generate a random list of 2700 elements
#     list_2700 = generate_list(2700)
#     # Benchmark the insertion_sort function with the generated list
#     benchmark(insertion_sort, list_2700)    

# @pytest.mark.performance
# def test_insertion_sort__list_3000_perf(benchmark):
    
#     # Generate a random list of 3000 elements
#     list_3000 = generate_list(3000)
#     # Benchmark the insertion_sort function with the generated list
#     benchmark(insertion_sort, list_3000)   