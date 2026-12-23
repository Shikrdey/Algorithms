# 4. Parent, Level info of vertex using BFS

from Week_3.queue import Queue # queue from week 3

def BFS_parent_level_info(AList, start_vertex):
    level, parent = {}, {}
    for vtx in AList.keys():
        level[vtx] = -1 
        parent[vtx] = -1

    q = Queue()
    level[start_vertex] = 0
    q.enqueue(start_vertex)
    while not q.isempty():
        curr_vtx = q.dequeue()
        for adj_vtx in AList[curr_vtx]:
            if level[adj_vtx] == -1:
                level[adj_vtx] = level[curr_vtx] + 1
                parent[adj_vtx] = curr_vtx
                q.enqueue(adj_vtx)
    return f"Parent: {parent}"+ "\n" + f"Level: {level}"

AList = {0: [1, 2], 1: [3, 4], 2: [4, 3], 3: [4], 4: []}

print(BFS_parent_level_info(AList, 0))
# Parent: {0: -1, 1: 0, 2: 0, 3: 1, 4: 1}
# Level: {0: 0, 1: 1, 2: 1, 3: 2, 4: 2}