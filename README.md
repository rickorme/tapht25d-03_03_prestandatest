# tapht25d-03_03_prestandatest

# Running Unit tests

## Insertion sort test
```bash
pytest -m "unit and insertion" -v
```

## Merge sort test
```bash
pytest -m "unit and merge" -v
```

# Running Performance tests

## Insertion sort test
```bash
pytest -m "performance and insertion" -v --benchmark-columns=mean,min,max --benchmark-time-unit=ms
```

### Sample results
```
----------------------------------------- benchmark: 11 tests -----------------------------------------
Name (time in ms)                          Mean                    Min                    Max          
-------------------------------------------------------------------------------------------------------
test_insertion_sort_perf[500]            4.3017 (1.0)           3.5399 (1.0)           6.0581 (1.0)    
test_insertion_sort_perf[1000]          20.5835 (4.78)         17.8005 (5.03)         27.4209 (4.53)   
test_insertion_sort_perf[2000]          75.1926 (17.48)        64.3579 (18.18)        99.5184 (16.43)  
test_insertion_sort_perf[3000]         242.3652 (56.34)       155.3763 (43.89)       405.9637 (67.01)  
test_insertion_sort_perf[4000]         334.9146 (77.86)       277.4983 (78.39)       408.6002 (67.45)  
test_insertion_sort_perf[5000]         581.1254 (135.09)      443.9297 (125.41)      686.3485 (113.29) 
test_insertion_sort_perf[10000]      2,858.2482 (664.44)    2,325.8099 (657.03)    4,386.2517 (724.03) 
test_insertion_sort_perf[20000]     10,332.7015 (>1000.0)   9,400.7920 (>1000.0)  10,878.1348 (>1000.0)
test_insertion_sort_perf[30000]     24,814.2608 (>1000.0)  20,128.5882 (>1000.0)  27,508.8183 (>1000.0)
test_insertion_sort_perf[40000]     51,998.6236 (>1000.0)  47,844.7948 (>1000.0)  58,928.8197 (>1000.0)
test_insertion_sort_perf[50000]     80,768.1540 (>1000.0)  73,805.5134 (>1000.0)  97,054.8646 (>1000.0)
-------------------------------------------------------------------------------------------------------
```

#### Graph
![Insertion sort benchmark graph](/docs/benchmark_diagram_insertion_sort.jpg)

## Merge sort test
```bash
pytest -m "performance and merge" -v --benchmark-columns=mean,min,max --benchmark-time-unit=ms
```

### Sample results
```
---------------------------------- benchmark: 11 tests -----------------------------------
Name (time in ms)                   Mean                 Min                 Max          
------------------------------------------------------------------------------------------
test_merge_sort_perf[500]         2.2581 (1.0)        1.2449 (1.0)        5.7682 (1.25)   
test_merge_sort_perf[1000]        3.4092 (1.51)       2.7903 (2.24)       4.6073 (1.0)    
test_merge_sort_perf[3000]        7.1847 (3.18)       6.0728 (4.88)       8.3795 (1.82)   
test_merge_sort_perf[2000]        8.0250 (3.55)       6.1161 (4.91)      10.2116 (2.22)   
test_merge_sort_perf[4000]       10.6106 (4.70)       8.5835 (6.90)      13.2593 (2.88)   
test_merge_sort_perf[5000]       12.1115 (5.36)      10.8512 (8.72)      13.1412 (2.85)   
test_merge_sort_perf[10000]      38.2526 (16.94)     29.3203 (23.55)     56.3867 (12.24)  
test_merge_sort_perf[20000]      60.7981 (26.92)     51.2742 (41.19)     65.2048 (14.15)  
test_merge_sort_perf[30000]      95.7925 (42.42)     70.6912 (56.79)    151.2181 (32.82)  
test_merge_sort_perf[40000]     109.4530 (48.47)    100.8697 (81.03)    128.3569 (27.86)  
test_merge_sort_perf[50000]     125.5589 (55.60)    113.5540 (91.22)    160.5087 (34.84)  
------------------------------------------------------------------------------------------
```

#### Graph
![Merge sort benchmark graph](/docs/benchmark_diagram_merge_sort.jpg)