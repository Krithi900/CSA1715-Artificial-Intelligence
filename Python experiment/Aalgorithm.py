graph = {
    'A': {'B': 1, 'C': 3},
    'B': {'D': 3, 'E': 1},
    'C': {'F': 2},
    'D': {'G': 2},
    'E': {'G': 3},
    'F': {'G': 1},
    'G': {}
}

h = {
    'A': 5, 'B': 4, 'C': 3,
    'D': 2, 'E': 2, 'F': 1, 'G': 0
}

open_list = [(h['A'], 0, 'A', ['A'])]
visited = []

while open_list:
    open_list.sort()
    f, g, node, path = open_list.pop(0)

    if node == 'G':
        print("Shortest Path:", path)
        print("Total Cost:", g)
        break

    if node not in visited:
        visited.append(node)

        for child, cost in graph[node].items():
            new_g = g + cost
            new_f = new_g + h[child]
            open_list.append((new_f, new_g, child, path + [child]))
