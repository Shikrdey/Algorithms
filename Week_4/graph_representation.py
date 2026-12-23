# 1. Graph Representation
# Args: V-list of vertices of the graph, E-list of tuples having edges

# Adjancey matrix 
def get_adj_matrix(V, E):
    size = len(V)
    import numpy as np
    amat = np.zeros(shape=(size, size))
    for (u, v) in E:
        amat[u, v] = 1
    return amat

# Adjancy List
def get_adj_list(V, E):
    alist = {}
    for i in V:
        alist[i] = []
    for (u,v) in E:
        alist[u].append(v)
    return alist

V = [0, 1, 2, 3, 4]
E = [(0, 1), (0, 2), (1, 3), (1, 4), (2, 4), (2, 3), (3, 4)]

print(get_adj_matrix(V, E)) 
''''
[[0. 1. 1. 0. 0.]
 [0. 0. 0. 1. 1.]
 [0. 0. 0. 1. 1.]
 [0. 0. 0. 0. 1.]
 [0. 0. 0. 0. 0.]]
'''
print(get_adj_list(V, E)) # {0: [1, 2], 1: [3, 4], 2: [4, 3], 3: [4], 4: []}