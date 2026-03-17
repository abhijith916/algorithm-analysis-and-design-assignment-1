from collections import defaultdict, deque
graph = {
    'A': ['C'],
    'B': ['C'],
    'C': ['D'],
    'D': ['E'],
    'E': []
}
def kahn_topological_sort(graph):
    in_degree = defaultdict(int)

    for u in graph:
        for v in graph[u]:
            in_degree[v] += 1
    queue = deque(sorted([u for u in graph if in_degree[u] == 0]))

    topo_order = []
    while queue:
        node = queue.popleft()
        topo_order.append(node)
        for neighbor in sorted(graph[node]):
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)
    return topo_order
def dfs_topological_sort(graph):
    visited = set()
    stack = []
    def dfs(node):
        visited.add(node)
        for neighbor in sorted(graph[node]):
            if neighbor not in visited:
                dfs(neighbor)
        stack.append(node)
    for node in sorted(graph):
        if node not in visited:
            dfs(node)
    stack.reverse()
    return stack
kahn_result = kahn_topological_sort(graph)
dfs_result = dfs_topological_sort(graph)
print("\nTopological Sort Results")
print("Kahn's Algorithm:", kahn_result)
print("DFS-Based:", dfs_result)
with open("topological_sort_results.txt", "w") as f:
    f.write("Topological Sort Results\n\n")
    f.write("Kahn's Algorithm:\n")
    f.write(" ".join(kahn_result) + "\n\n")
    f.write("DFS-Based:\n")
    f.write(" ".join(dfs_result) + "\n")
print("\nResults saved to topological_sort_results.txt")