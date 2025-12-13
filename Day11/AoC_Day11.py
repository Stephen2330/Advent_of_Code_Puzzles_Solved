# Cuenta todas las rutas simples (sin repetir nodos) desde you hasta out

import sys
from collections import defaultdict

INPUT_FILE = "input.txt"
START = "you"
END = "out"

def read_graph(path):
    g = defaultdict(list)
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if ":" not in line:
                continue
            node, rest = line.split(":", 1)
            node = node.strip()   # <-- Faltaba asignar el strip
            outs = [x for x in rest.strip().split() if x]
            g[node].extend(outs)

            for t in outs:
                if t not in g:
                    g.setdefault(t, [])
    return g

def count_paths_dfs(graph, start=START, end=END):
    count = 0
    path = []

    def dfs(u, visited):
        nonlocal count
        path.append(u)
        visited.add(u)

        if u == end:
            count += 1
        else:
            for v in graph.get(u, []):
                if v not in visited:
                    dfs(v, visited)

        visited.remove(u)
        path.pop()

    if start not in graph:
        return 0

    dfs(start, set())
    return count


# ------------------------------
# EJECUCIÓN DIRECTA SIN MAIN()
# ------------------------------
graph = read_graph(INPUT_FILE)
total = count_paths_dfs(graph)
print(total)




#Parte 2

