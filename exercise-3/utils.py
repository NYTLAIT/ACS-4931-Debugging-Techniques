"""Utility functions."""

def merge_sort(arr):
    """Sort the list in-place using the merge sort algorithm."""
    if len(arr) <= 1:
        return # already sorted
 
    # Finding the midpoint of the array
    mid = len(arr) // 2

    # Dividing the array elements into 2 halves
    left_side = arr[:mid]
    print(f'left_side: {left_side}')
    right_side = arr[mid:]
    print(f'right_side: {right_side}')

    # Sorting the first and second half
    merge_sort(left_side)
    merge_sort(right_side)

    i = j = k = 0

    # Copy data to temp arrays L[] and R[]
    while i < len(left_side) and j < len(right_side):
        print(f'------ FIRST WHILE START - k: {k}, i: {i}, j: {j}')
        print(f'left_side: {left_side}, right_side: {right_side}')
        print(f'arr: {arr}')
        if left_side[i] > right_side[j]:
            arr[k] = left_side[i]
            i += 1
            print(f'FIRST WHILE (LEFT) - k: {k}, -i-: {i}, j: {j}')
        else:
            arr[k] = right_side[j]
            j += 1
            print(f'FIRST WHILE (RIGHT) - k: {k}, i: {i}, -j-: {j}')
        k += 1
        print(f'FIRST WHILE END - k: {k}, i: {i}, j: {j}')
        print(f'arr: {arr}')

    # Checking if any element was left
    while i < len(left_side):
        arr[k] = left_side[i]
        i += 1
        k += 1
        print(f'SECOND WHILE - k: {k}, -i-: {i}, j: {j}')
        print(f'arr: {arr}')

    while j < len(right_side):
        arr[k] = right_side[j]
        j += 1
        k += 1
        print(f'SECOND WHILE - k: {k}, i: {i}, -j-: {j}')
        print(f'arr: {arr}')

def binary_search(arr, elem):
    """Return the index of the given element within a sorted array."""
    low = 0
    high = len(arr) - 1
    mid = 0
  
    while low < high: 
  
        mid = (high + low) // 2
        print(f'mid: {mid}')
  
        # Check if elem is present at mid 
        if arr[mid] < elem: 
            low = mid + 1
  
        # If elem is greater, ignore left half 
        elif arr[mid] > elem: 
            high = mid - 1
  
        # If elem is smaller, ignore right half 
        else: 
            return mid 
  
    # If we reach here, then the element was not present 
    return -1
