import random

def insertion_sort(lst):
    '''
    Descrioption of the insertion sort algorithm:
    The insertion sort algorithm builds the sorted list one item at a time. 
    It takes each element from the input list and finds the correct position for it in the sorted list    
    Time complexity of this function is:
    - Worst case: O(n^2) (when the list is reverse sorted - each element needs to be compared with every other element)
    '''

    result = []
    for item in lst:
        inserted = False
        index = 0
        while not inserted and index < len(result):
            if item < result[index]:
                result.insert(index, item)
                inserted = True
            index += 1
        if not inserted:
            result.append(item)
    return result

def generate_list(size):
    # This creates a list of 'size' length
    # Each element is a random integer between 0 and 1,000,000
    return [random.randint(0, 1000000) for _ in range(size)]