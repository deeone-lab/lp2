def find(parent, i):
    if parent[i] != i:
        parent[i] = find(parent, parent[i])
    return parent[i]
 
def union(parent, rank, x, y):
    root_x = find(parent, x)
    root_y = find(parent, y)
    if rank[root_x] < rank[root_y]:
        parent[root_x] = root_y
    elif rank[root_x] > rank[root_y]:
        parent[root_y] = root_x
    else:
        parent[root_y] = root_x
        rank[root_x] += 1
 
def greedy_mst(vertices, edges):
    edges.sort(key=lambda x: x[2])
    parent = list(range(vertices))
    rank = [0] * vertices
    mst = []
    total_cost = 0
    for u, v, weight in edges:
        if find(parent, u) != find(parent, v):
            union(parent, rank, u, v)
            mst.append((u, v, weight))
            total_cost += weight
    return mst, total_cost
 
vertices = 4
edges = [
    (0, 1, 10),
    (0, 2, 6),
    (0, 3, 5),
    (1, 3, 15),
    (2, 3, 4)
]
mst, cost = greedy_mst(vertices, edges)
print("Edges in MST:")
for u, v, w in mst:
    print(f"  {u} -- {v}  weight: {w}")
print(f"Total Cost: {cost}")