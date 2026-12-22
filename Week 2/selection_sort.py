# 3. Selection Sort
# Args: L-list of numbers
# Retures: Sorted List

def selction_sort(L):
    if len(L)<2:
        return L
    for i in range(len(L)):
        minpose=i
        for j in range(i+1, len(L)):
            if L[minpose] > L[j]:
                minpose = j
        L[minpose], L[i] = L[i], L[minpose]
    return L

L = [3,9,2,1,21,7,12,540,44]
print(selction_sort(L)) # [1, 2, 3, 7, 9, 12, 21, 44, 540]