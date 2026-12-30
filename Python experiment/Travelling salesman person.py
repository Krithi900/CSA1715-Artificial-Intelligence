import itertools

cost = [
    [0, 10, 15, 20],
    [10, 0, 35, 25],
    [15, 35, 0, 30],
    [20, 25, 30, 0]
]

cities = [0, 1, 2, 3]
min_cost = 9999

for path in itertools.permutations(cities[1:]):
    route = (0,) + path + (0,)
    total = 0

    for i in range(len(route)-1):
        total += cost[route[i]][route[i+1]]

    if total < min_cost:
        min_cost = total
        best_path = route

print("Best Path:", best_path)
print("Minimum Cost:", min_cost)
