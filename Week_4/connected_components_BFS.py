# 5. Connected Components using BFS

from Week_3.queue import Queue # queue from week 3
from Week_4.bfs import BFSList # BFSList function from bfs.py

def components(AList):
    component = {}
    compID, seen = 0, 0
    for v in AList.keys():
        component[v] = -1
    while seen < max(AList.keys()):
        startV = min(i for i in AList.keys() if component[i] == -1)
        visited = BFSList(AList, startV)
        for v in visited.keys():
            if visited[v]:
                seen +=1
                component[v] = compID
        compID+=1
    return component

AList = {
    0: [1],
    1: [2],
    2: [0],
    3: [4, 6],
    4: [3, 7],
    5: [3, 7],
    6: [5],
    7: [4, 8],
    8: [5, 9],
    9: [8]
}

print(components(AList)) # {0: 0, 1: 0, 2: 0, 3: 1, 4: 1, 5: 1, 6: 1, 7: 1, 8: 1, 9: 1}