# 2. Single Source Shortest Path - Bellman-Ford Algo

def bellman_ford_list(Wlist, s):
    inf = float('inf')
    distance = {}
    for i in Wlist.keys():
        distance[i] = inf
    distance[s] = 0
    for i in Wlist.keys(): # n-1 edge relaxation
        for u in Wlist.keys():
            for v, d in Wlist[u]:
                if distance[v] > distance[u] + d:
                    distance[v] = distance[u] + d
    return distance




dedges = [
    (0, 1, 10),
    (0, 7, 8),
    (1, 5, 2),
    (2, 1, 1),
    (2, 3, 1),
    (3, 4, 3),
    (4, 5, -1),
    (5, 2, -2),
    (6, 1, -4),
    (6, 5, -1),
    (7, 6, 1)
]
size = 8
WL = {}
for i in range(size):
    WL[i] = []
for u, v, d in dedges:
    WL[u].append((v,d))

print(bellman_ford_list(WL, 0)) # {0: 0, 1: 5, 2: 5, 3: 6, 4: 9, 5: 7, 6: 9, 7: 8}