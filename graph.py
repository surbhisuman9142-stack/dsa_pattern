graph = {
    0 : [1,2],
    1 : [0,3],
    2 : [0,3],
    3 : [1,2],
}
print(graph[0])#graph using adjacency list

#dfs
graph = {
    0 : [1,2],
    1 : [0,3],
    2 : [0,3],
    3 : [1,2],
} 
visited = set()
def dfs(node):
    if node in visited:
        return
    visited.add(node)
    print(node)
    for neighbor in graph[node]:
        dfs(neighbor)
dfs(0)

#bfs
raph = {
    0 : [1,2],
    1 : [0,3],
    2 : [0,3],
    3 : [1,2],
} 
from collections import deque
def bfs(graph,start):
    visited = set([start])
    queue = deque([start])
    while queue:
        node = queue.popleft()
        print(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
bfs(graph,0)
