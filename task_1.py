import networkx as nx
import matplotlib.pyplot as plt
import pickle

G = nx.Graph()

stations = [
    "Central", "North", "South", "West", "East",
    "Museum", "Park", "River", "University"
]

G.add_nodes_from(stations)

edges = [
    ("Central", "North", 4),
    ("Central", "South", 6),
    ("Central", "West", 5),
    ("Central", "East", 3),
    ("North", "Museum", 4),
    ("South", "Park", 7),
    ("West", "River", 5),
    ("East", "University", 4),
    ("Museum", "University", 6)
]

G.add_weighted_edges_from(edges)

plt.figure(figsize=(8, 6))
pos = nx.spring_layout(G)
nx.draw(G, pos, with_labels=True, node_size=800, node_color='skyblue', font_size=9)
labels = nx.get_edge_attributes(G, 'weight')
nx.draw_networkx_edge_labels(G, pos, edge_labels=labels)
plt.title("Транспортна мережа метро (ваговий граф)")
plt.show()

print("Кількість вершин:", G.number_of_nodes())
print("Кількість ребер:", G.number_of_edges())
print("Ступені вершин:")
for node, deg in G.degree():
    print(f"{node}: {deg}")

with open("graph.pkl", "wb") as f:
    pickle.dump(G, f)
