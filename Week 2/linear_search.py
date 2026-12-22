# 1. Linear Naive Search
# Args: L-list of numbers, v-searching number
# Returns: Index i, if element is found else False

def naivesearch(L, v):
    for i in range(len(L)):
        if L[i] == v:
            return i
    return False

L = [2,5,7,8,10,12]
print(naivesearch(L, 8)) # 3
print(naivesearch(L, 21)) # False