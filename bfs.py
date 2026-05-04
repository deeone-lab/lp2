from collections import deque
 
def bfs(graph, start):
    visited = {start}
    queue = deque([start])
    traversal = []
 
    while queue:
        vertex = queue.popleft()
        traversal.append(vertex)
        for neighbor in graph[vertex]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    return traversal
 
graph = {
    0: [1, 2],
    1: [0, 3, 4],
    2: [0, 5, 6],
    3: [1],
    4: [1],
    5: [2],
    6: [2]
}
 
print("BFS Traversal starting from vertex 0:")
print(" -> ".join(map(str, bfs(graph, 0))))
 
