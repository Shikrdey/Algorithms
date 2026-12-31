# 1. Single Source Shortest path : Dijkstra's Algo

def dijkstras_list(Wlist, s):
    inf = 1 + len(Wlist.keys()) * max([d for u in Wlist.keys() for (v,d) in Wlist[u]])

    visited, distance = {}, {}
    for v in Wlist.keys():
        visited[v] = False
        distance[v] = inf
    distance[s] = 0
    for v in Wlist.keys():
        min_dist = min([distance[v] for v in Wlist.keys() if not visited[v]])
        nextv_list = [v for v in Wlist.keys() if not visited[v] and distance[v] == min_dist]
        next_v = min(nextv_list)
        visited[next_v] = True
        for v,d in Wlist[next_v]:
            if distance[v] > distance[next_v] + d:
                distance[v] = distance[next_v] + d
    return distance


dedges = [
(0, 1, 10),
(0, 2, 80),
(1, 2, 6),
(1, 4, 20),
(2, 3, 70),
(4, 5, 50),
(4, 6, 5),
(5, 6, 10),
]

size = 7
WL = {}
for i in range(size):
    WL[i] = []
for u, v, d in dedges:
    WL[u].append((v,d))

print(dijkstras_list(WL, 0)) # {0: 0, 1: 10, 2: 16, 3: 86, 4: 30, 5: 80, 6: 35}