# 3. Depth First Search 

from Week_3.stack import Stack # stack from week 3


def DFSList(AList, start_vertex):
    visited = {}
    for each_vertex in AList.keys():
        visited[each_vertex] = False
    st = Stack()
    st.push(start_vertex)
    while not st.isempty():
        current_vertex = st.pop()
        if not visited[current_vertex]: # adjacents of current vertex is pushed to stack
            visited[current_vertex] = True
            for adj_vertex in AList[current_vertex]:
                st.push(adj_vertex)
    return visited

if __name__=="__main__":
        
    AList = {0: [1, 2], 1: [3, 4], 2: [4, 3], 3: [4], 4: []}

    print(DFSList(AList, 0)) # {0: True, 1: True, 2: True, 3: True, 4: True}
