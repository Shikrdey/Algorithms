# 2. Breadth First Search

from Week_3.queue import Queue # queue from week 3 

def BFSList(AList, start_vertex):
    visited = {}
    for i in AList.keys():
        visited[i] = False
    q = Queue()
    visited[start_vertex] = True
    q.enqueue(start_vertex)
    while (not q.isempty()):
        curr_vertex = q.dequeue()
        for adj_vertex in AList[curr_vertex]:
            if not visited[adj_vertex]:
                visited[adj_vertex] = True
                q.enqueue(adj_vertex)
    return visited

if __name__=="__main__":

    AList = {0: [1, 2], 1: [3, 4], 2: [4, 3], 3: [4], 4: []}

    print(BFSList(AList, 0)) # {0: True, 1: True, 2: True, 3: True, 4: True}