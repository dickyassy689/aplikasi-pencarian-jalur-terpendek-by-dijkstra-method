import heapq


def dijkstra(graph, start):
    dist = {n: float("inf") for n in graph}
    prev = {n: None for n in graph}
    dist[start] = 0

    visited = set()
    pq = [(0, start)]
    steps = []
    step_no = 1

    while pq:
        d, u = heapq.heappop(pq)
        if u in visited:
            continue
        visited.add(u)

        steps.append(f"Langkah {step_no}: Kunjungi simpul '{u}' (jarak sementara = {d})")
        step_no += 1

        for v, w in graph[u]:
            if v in visited:
                continue
            new_dist = d + w
            if new_dist < dist[v]:
                old = "∞" if dist[v] == float("inf") else dist[v]
                dist[v] = new_dist
                prev[v] = u
                heapq.heappush(pq, (new_dist, v))
                steps.append(
                    f"    -> Relaksasi edge {u} → {v} (bobot {w}): "
                    f"{old} diperbarui menjadi {new_dist}"
                )

    return dist, prev, steps


def build_path(prev, start, target):
    if prev[target] is None and target != start:
        return None

    path = []
    node = target
    while node is not None:
        path.append(node)
        if node == start:
            break
        node = prev[node]
    path.reverse()

    if path[0] != start:
        return None
    return path
