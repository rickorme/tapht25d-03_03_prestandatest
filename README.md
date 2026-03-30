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
------------------------------------ benchmark: 10 tests ------------------------------------
Name (time in ms)                      Mean                 Min                 Max          
---------------------------------------------------------------------------------------------
test_insertion_sort_perf[500]        3.9839 (1.0)        3.4861 (1.0)        4.2905 (1.0)    
test_insertion_sort_perf[1000]      15.4222 (3.87)      14.3006 (4.10)      16.7458 (3.90)   
test_insertion_sort_perf[2000]      70.1156 (17.60)     59.0460 (16.94)    108.3679 (25.26)  
test_insertion_sort_perf[2200]      77.1003 (19.35)     74.1777 (21.28)     78.9900 (18.41)  
test_insertion_sort_perf[2400]      91.2555 (22.91)     86.0101 (24.67)     95.2959 (22.21)  
test_insertion_sort_perf[2600]     113.9839 (28.61)    111.8340 (32.08)    120.7069 (28.13)  
test_insertion_sort_perf[2800]     123.0367 (30.88)    116.3089 (33.36)    127.5177 (29.72)  
test_insertion_sort_perf[3000]     137.1215 (34.42)    132.6910 (38.06)    145.3281 (33.87)  
test_insertion_sort_perf[4000]     245.8475 (61.71)    240.4063 (68.96)    256.3200 (59.74)  
test_insertion_sort_perf[5000]     401.6643 (100.82)   378.5683 (108.59)   413.8310 (96.45)  
---------------------------------------------------------------------------------------------
```

## Merge sort test
```bash
pytest -m "performance and merge" -v --benchmark-columns=mean,min,max --benchmark-time-unit=ms
```

### Sample results
```
----------------------------------- benchmark: 11 tests -----------------------------------
Name (time in ms)                     Min                 Max                Mean          
-------------------------------------------------------------------------------------------
test_merge_sort_perf[5000]         9.1633 (1.0)       10.2907 (1.0)        9.6882 (1.0)    
test_merge_sort_perf[10000]       18.3140 (2.00)      21.6786 (2.11)      19.3001 (1.99)   
test_merge_sort_perf[20000]       40.0161 (4.37)      45.9845 (4.47)      42.6581 (4.40)   
test_merge_sort_perf[30000]       59.0293 (6.44)      72.1883 (7.01)      65.0964 (6.72)   
test_merge_sort_perf[40000]       80.1352 (8.75)      87.9245 (8.54)      84.6876 (8.74)   
test_merge_sort_perf[50000]      103.4896 (11.29)    111.6247 (10.85)    108.2841 (11.18)  
test_merge_sort_perf[60000]      125.1429 (13.66)    133.6945 (12.99)    129.9645 (13.41)  
test_merge_sort_perf[70000]      150.7158 (16.45)    195.0620 (18.96)    162.5436 (16.78)  
test_merge_sort_perf[80000]      174.0222 (18.99)    180.3041 (17.52)    176.0049 (18.17)  
test_merge_sort_perf[90000]      199.5253 (21.77)    208.8016 (20.29)    204.6039 (21.12)  
test_merge_sort_perf[100000]     218.5873 (23.85)    260.4844 (25.31)    233.5138 (24.10)  
-------------------------------------------------------------------------------------------
```