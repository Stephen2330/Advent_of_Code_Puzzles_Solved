import itertools

# Parseo input
dist = {}
cities = set()

with open("input.txt", 'r') as f:
    for line in f:
        line = line.strip()
        if not line:
            continue

        # "London to Dublin = 464"
        parts = line.split()
        A = parts[0]
        B = parts[2]
        d = int(parts[4])

        dist[(A, B)] = d
        dist[(B, A)] = d

        cities.add(A)
        cities.add(B)

cities = list(cities)

# Evaluar todas las rutas posibles
min_distance = float("inf")
max_distance = 0
min_route = None
max_route = None

for perm in itertools.permutations(cities):
    total = 0
    valid = True

    for i in range(len(perm) - 1):
        pair = (perm[i], perm[i + 1])
        if pair not in dist:
            valid = False
            break
        total += dist[pair]

    # <-- Aquí fuera del for interno: ya tenemos la distancia total para la perm si es válida
    if valid:
        if total < min_distance:
            min_distance = total
            min_route = perm
        if total > max_distance:
            max_distance = total
            max_route = perm

print("Parte 1 - Ruta más corta:", min_distance, "ruta:", " -> ".join(min_route))
print("Parte 2 - Ruta más larga:", max_distance, "ruta:", " -> ".join(max_route))
