EDGES = [
    ("A", "B", 4),
    ("A", "D", 6),
    ("B", "C", 3),
    ("B", "E", 4),
    ("B", "F", 5),
    ("C", "H", 6),
    ("D", "F", 2),
    ("D", "G", 4),
    ("E", "H", 6),
    ("F", "H", 5),
    ("G", "H", 7),
]

NODES = ["A", "B", "C", "D", "E", "F", "G", "H"]


def build_graph(edges=EDGES, nodes=NODES):
    graph = {n: [] for n in nodes}
    for u, v, w in edges:
        graph[u].append((v, w))
    return graph


GRAPH = build_graph()
