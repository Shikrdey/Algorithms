# 4. Insertion Sort
# In each iteration, compare current element with previous and swap them when required

def insertion_sort(L):
    if len(L)<2:
        return L
    for i in range(len(L)):
        j = i
        while (j>0 and L[j]<L[j-1]):
            L[j], L[j-1] = L[j-1], L[j]
            j-=1
        # list sorted till i
    return L

L = [23, 31, 11, 8, 20, 33, 27, 450, 333]
print(insertion_sort(L))