# 5. Merge Sort
# Args: L-list of numbers
# Returns: Sorted list

def merge(A,B): # Merge 2 sorted lists
    m,n = len(A), len(B)
    C, i, j = [], 0, 0
    while (i<m) and (j<n):
        if A[i] <= B[j]:
            C.append(A[i])
            i+=1
        else:
            C.append(B[j])
            j+=1
    while i<m:
        C.append(A[i])
        i+=1
    while j<n:
        C.append(B[j])
        j+=1
    return C

def mergesort(L): # recursively break the list into 2 halves and call merge
    if len(L)<2:
        return L
    first = mergesort(L[:len(L)//2])
    second = mergesort(L[len(L)//2:])
    return merge(first, second)

L = [2,6,7,3,4,28,52,42,99,73,64]
print(mergesort(L)) # [2, 3, 4, 6, 7, 28, 42, 52, 64, 73, 99]