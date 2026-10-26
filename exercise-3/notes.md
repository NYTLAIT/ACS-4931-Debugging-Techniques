# Back Trace
- line 13 merge sort: list index out of range
# Forward Trace merge_sort function
- takes in list of integers as argument
- early return if less than or equal to one element
- mid is found by dividing the len of arr by 2 (index)
- left side is the left of the array cut from mid and right the opposite
LOOKS GOOD SO FAR

FUNCTION CALL OF FUNCTION INSIDE THE FUNCTION
1. calls the function of itself in the function - wouldnt that result to never ending 

MOVING ON
- assigns 0 to i, j, and k

---- FIRST WHILE LOOP
- while i is less than the length of left side and j is less than the lenght of the right side
- if the left[i] is greater than right[j] then move the pointer of the left array up and set the arr[k] to left[i]
- else arr[k] = right[j] and move the right pointer up
- move the arr pointer up
SEEMS RIGHT

---- NEXT TWO LOOPS
- while i is less than left len or j is less than right side len then keep adding those to arr[k] and go up
1. k is never += for those

# ADDING PRINT STATEMENTS
- first time while loop runs: printed left and right side arrays and both came out as the first and second element of the original array
- initialization of the left and right side arrays: as expected, the function inside the function goes until there is only one element and cant floor divide any more, still doesnt explain why the index error on the second while loop, specifically the right side
1. right_side using i index instead of j 