# 3. All pairs shortest path - Floyed Warshall
import numpy as np 

def floydwarshall(WMat):
    rows, cols, x = WMat.shape
    inf = float('inf')
    sp = np.zeros(shape= (size, size, cols+1))
    for i in range(rows):
        for j in range(cols):
            if WMat[i, j, 0] == 1:
                sp[i, j, 0] = WMat[i, j, 1]
            else:
                sp[i, j, 0] = inf
    for k in range(1, cols+1):
        for i in range(rows):
            for j in range(cols):
                sp[i, j, k] = min(sp[i, j, k-1], sp[i, k-1, k-1]+ sp[k-1,j,k-1])
    return sp[:, :, cols]

edges = [(0,1,10),(0,7,8),(1,5,2),(2,1,1),(2,3,1),(3,4,3),(4,5,-1),(5,2,-2),(6,1,-4),(6,5,-1),(7,6,1)]
size = 8
W = np.zeros(shape=(size,size,2))
for (i,j,w) in edges:
    W[i,j,0] = 1
    W[i,j,1] = w    
print(W)
print(floydwarshall(W))