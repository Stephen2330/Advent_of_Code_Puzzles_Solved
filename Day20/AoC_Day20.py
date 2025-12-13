#!/usr/bin/env python3
from pathlib import Path
from collections import defaultdict, deque

# ------------------------------------------------------------
# Leer input
# ------------------------------------------------------------
regex = Path("input.txt").read_text().strip()
regex = regex[1:-1]   # quitar ^ y $

# ------------------------------------------------------------
# Construcción del grafo
# ------------------------------------------------------------
dirs = {
    'N': (0, -1),
    'S': (0, 1),
    'E': (1, 0),
    'W': (-1, 0),
}

graph = defaultdict(set)

current_positions = {(0, 0)}
stack = []

for ch in regex:
    if ch in dirs:
        dx, dy = dirs[ch]
        next_positions = set()
        for x, y in current_positions:
            nx, ny = x + dx, y + dy
            graph[(x, y)].add((nx, ny))
            graph[(nx, ny)].add((x, y))
            next_positions.add((nx, ny))
        current_positions = next_positions

    elif ch == '(':
        stack.append((current_positions.copy(), set()))

    elif ch == '|':
        start, ends = stack[-1]
        ends.update(current_positions)
        current_positions = start.copy()

    elif ch == ')':
        start, ends = stack.pop()
        ends.update(current_positions)
        current_positions = ends

# ------------------------------------------------------------
# BFS para distancias
# ------------------------------------------------------------
dist = {}
q = deque([(0, 0, 0)])
dist[(0, 0)] = 0

while q:
    x, y, d = q.popleft()
    for nx, ny in graph[(x, y)]:
        if (nx, ny) not in dist:
            dist[(nx, ny)] = d + 1
            q.append((nx, ny, d + 1))

# ------------------------------------------------------------
# Resultados
# ------------------------------------------------------------
print("Parte 1:", max(dist.values()))
print("Parte 2:", sum(d >= 1000 for d in dist.values()))
