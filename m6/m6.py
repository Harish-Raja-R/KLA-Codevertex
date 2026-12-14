import sys
from collections import deque


def solve_case(n, m, source, destination, edges):
    # Disjoint Set Union (DSU)
    parent = list(range(n + 1))
    size = [1] * (n + 1)

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]  # Path compression
            x = parent[x]
        return x

    def union(a, b):
        ra = find(a)
        rb = find(b)

        if ra == rb:
            return False

        # Union by size
        if size[ra] < size[rb]:
            ra, rb = rb, ra

        parent[rb] = ra
        size[ra] += size[rb]
        return True

    # Build the graph and count connected components
    graph = [[] for _ in range(n + 1)]
    circuits = n
    largest_circuit = 1 if n > 0 else 0

    for a, b in edges:
        graph[a].append(b)
        graph[b].append(a)

        if union(a, b):
            circuits -= 1
            root = find(a)
            largest_circuit = max(largest_circuit, size[root])

    # Find shortest path using BFS
    if source == destination:
        min_wires = 0
    else:
        distance = [-1] * (n + 1)
        distance[source] = 0
        queue = deque([source])

        while queue:
            current = queue.popleft()

            if current == destination:
                break

            for neighbor in graph[current]:
                if distance[neighbor] == -1:
                    distance[neighbor] = distance[current] + 1
                    queue.append(neighbor)

        min_wires = distance[destination]

    return circuits, largest_circuit, min_wires


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return

    t = data[0]
    pos = 1
    answers = []

    for _ in range(t):
        n, m, source, destination = data[pos:pos + 4]
        pos += 4

        edges = []
        for _ in range(m):
            a, b = data[pos], data[pos + 1]
            edges.append((a, b))
            pos += 2

        result = solve_case(n, m, source, destination, edges)
        answers.append(" ".join(map(str, result)))

    print("\n".join(answers))


if __name__ == "__main__":
    main()
