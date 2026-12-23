# 1. Quick Sort
# Args: L-list of numbers, Lower index, Upper index
# Returns: Sorted list

# Args: L-list of integers, lower-starting index, upper-ending index
# Returns: Index position of pivot element finally it is placed
def partition(L, lower, upper):
    pivot = L[lower]
    i = lower
    for j in range(lower+1, upper+1):
        if L[j]<=pivot:
            i+=1
            L[i], L[j] = L[j], L[i]
    L[lower], L[i] = L[i], L[lower]
    return i # Pivot index position 

# Args: L-list of numbers, lower-starting index, upper-ending index
# Returns: Finally sorted list L
def quicksort(L, lower, upper):
    if lower<upper:
        pivot_pos = partition(L, lower, upper)
        quicksort(L, lower, pivot_pos-1)
        quicksort(L, pivot_pos+1, upper)
    return L

L = [12, 5, 4, 7, 71, 67, 88, 27]
print(quicksort(L, 0, 7)) # [4, 5, 7, 12, 27, 67, 71, 88]