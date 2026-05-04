import heapq
 
def dijkstra(graph, start):
    dist = {node: float('inf') for node in graph}
    dist[start] = 0
    prev = {node: None for node in graph}
    heap = [(0, start)]
 
    while heap:
        cost, u = heapq.heappop(heap)
        if cost > dist[u]:
            continue
        for v, weight in graph[u]:
            new_cost = dist[u] + weight
            if new_cost < dist[v]:
                dist[v] = new_cost
                prev[v] = u
                heapq.heappush(heap, (new_cost, v))
 
    return dist, prev
 
def get_path(prev, end):
    path = []
    current = end
    while current is not None:
        path.append(current)
        current = prev[current]
    return path[::-1]
 
graph = {
    'A': [('B', 1), ('C', 4)],
    'B': [('A', 1), ('C', 2), ('D', 5)],
    'C': [('A', 4), ('B', 2), ('D', 1)],
    'D': [('B', 5), ('C', 1)]
}
start = 'A'
dist, prev = dijkstra(graph, start)
print(f"Shortest distances from {start}:")
for node, d in dist.items():
    path = get_path(prev, node)
    print(f"  To {node}: {d}  Path: {' -> '.join(path)}")