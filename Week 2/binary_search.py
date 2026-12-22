# 2. Binary Search
# Args: L-list of numbers, v-searching number
# Pre-condition: Input list must be sorted
# Returns: Index i, if element is found else False

def binary_search(L, v):
    low, high = 0, len(L)-1
    while low <= high:
        mid = (low+high)//2
        if L[mid] == v:
            return mid 
        elif L[mid] < v:
            low = mid + 1
        else:
            high = mid -1
    return False

L = [2,5,8,21,25,30,41]
print(binary_search(L, 5)) # 1
print(binary_search(L, 99)) # False