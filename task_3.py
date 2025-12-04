import pickle
import heapq

with open("graph.pkl", "rb") as f:
    G = pickle.load(f)

def dijkstra(graph, start):
    distances = {node: float('inf') for node in graph.nodes()}
    distances[start] = 0
    pq = [(0, start)]

    while pq:
        current_distance, current_node = heapq.heappop(pq)

        if current_distance > distances[current_node]:
            continue

        for neighbor, attrs in graph[current_node].items():
            weight = attrs['weight']
            distance = current_distance + weight

            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(pq, (distance, neighbor))

    return distances

start_node = "Central"
shortest_paths = dijkstra(G, start_node)

print("Найкоротші шляхи від Central:")
for node, dist in shortest_paths.items():
    print(f"{node}: {dist}")
