import networkx as nx
from collections import deque
import pickle

with open("graph.pkl", "rb") as f:
    G = pickle.load(f)

def dfs(graph, start, visited=None):
    if visited is None:
        visited = []
    visited.append(start)

    for neighbor in graph.neighbors(start):
        if neighbor not in visited:
            dfs(graph, neighbor, visited)
    return visited

def bfs(graph, start):
    visited = []
    queue = deque([start])

    while queue:
        node = queue.popleft()
        if node not in visited:
            visited.append(node)
            for neighbor in graph.neighbors(node):
                queue.append(neighbor)
    return visited

start_node = "Central"

print("DFS:", dfs(G, start_node))
print("BFS:", bfs(G, start_node))
