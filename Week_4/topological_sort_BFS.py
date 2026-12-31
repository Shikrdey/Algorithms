# 7. Topological Sorting using BFS

from Week_3.queue import Queue

def toposortlist(Alist):
    indegree, toposort = {}, []
    zerodegreeq = Queue()
    for u in Alist.keys():
        indegree[u] = 0
    for u in Alist.keys():
        for v in Alist[u]:
            indegree[v] +=1 

    for u in Alist.keys():
        if indegree[u] == 0:
            zerodegreeq.enqueue(u)
    while not zerodegreeq.isempty():
        curr_vertex = zerodegreeq.dequeue()
        toposort.append(curr_vertex)

        indegree[curr_vertex] -= 1

        for adj_vertex in Alist[curr_vertex]:
            indegree[adj_vertex] -= 1
            if indegree[adj_vertex] == 0:
                zerodegreeq.enqueue(adj_vertex)
    return toposort

Alist = {0: [2,3,4], 1: [2,7], 2:[5], 3:[5,7], 4:[7], 5:[6], 6:[7], 7:[]}
print(toposortlist(Alist)) # [0, 1, 3, 4, 2, 5, 6, 7]