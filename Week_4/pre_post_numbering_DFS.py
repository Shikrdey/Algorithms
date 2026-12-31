# 6. Pre Post Numbering using DFS

visited, pre, post = {}, {}, {}

def DFSinitPrePost(AList):
    for each_vertex in AList.keys():
        visited[each_vertex] = False
        pre[each_vertex], post[each_vertex] = -1, -1

def DFSListPrePost(AList, v, count):
    visited[v] = True
    pre[v] = count
    count +=1
    for adj_vtx in AList[v]:
        if not visited[adj_vtx]:
            count = DFSListPrePost(AList, adj_vtx, count)
    post[v] = count
    count +=1 
    return count

AList = {
    0:[1, 4],
    1:[0],
    2: [],
    3: [],
    4: [0, 8, 9],
    5: [],
    6: [],
    7: [],
    8: [4, 9],
    9: [8, 4]
}

DFSinitPrePost(AList)

print(DFSListPrePost(AList, 0, 0)) # 10

print("Visited:", visited) # Visited: {0: True, 1: True, 2: False, 3: False, 4: True, 5: False, 6: False, 7: False, 8: True, 9: True}

print("Pre:", pre) # Pre: {0: 0, 1: 1, 2: -1, 3: -1, 4: 3, 5: -1, 6: -1, 7: -1, 8: 4, 9: 5}

print("Post", post) # Post {0: 9, 1: 2, 2: -1, 3: -1, 4: 8, 5: -1, 6: -1, 7: -1, 8: 7, 9: 6}

