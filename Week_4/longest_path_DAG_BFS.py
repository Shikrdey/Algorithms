# 8. Longest path in DAG using BFS

from Week_3.queue import Queue

def longestpath(Alist):
    indegree, lpath = {}, {}

    for i in Alist.keys():
        indegree[i] = 0
        lpath[i] = 0
    for i in Alist.keys():
        for u in Alist[i]:
            indegree[u] += 1
    zerodegreeq = Queue()
    for i in indegree.keys():
        if indegree[i] == 0:
            zerodegreeq.enqueue(i)

    while not zerodegreeq.isempty():
        curr_vtx = zerodegreeq.dequeue()
        indegree[curr_vtx] -= 1
        for i in Alist[curr_vtx]:
            indegree[i] -= 1
            lpath[i] = max(lpath[i], lpath[curr_vtx]+1)
            if indegree[i] == 0:
                zerodegreeq.enqueue(i)
    return lpath


Alist = {0: [2,3,4], 1: [2,7], 2:[5], 3:[5,7], 4:[7], 5:[6], 6:[7], 7:[]}
print(longestpath(Alist)) 
# {0: 0, 1: 0, 2: 1, 3: 1, 4: 1, 5: 2, 6: 3, 7: 4}