#!/usr/bin/env python3
"""
Advent of Code 2019 - Day 6
Universal Orbit Map
Solución completa: Parte 1 y Parte 2
"""

from collections import defaultdict, deque

INPUT_FILE = "input.txt"


def main():
    parent = {}
    graph = defaultdict(list)

    # ---------- Leer input ----------
    with open(INPUT_FILE) as f:
        for line in f:
            if not line.strip():
                continue
            a, b = line.strip().split(")")
            parent[b] = a
            graph[a].append(b)
            graph[b].append(a)  # para Parte 2

    # ---------- Parte 1 ----------
    total_orbits = 0
    for obj in parent:
        cur = obj
        while cur in parent:
            cur = parent[cur]
            total_orbits += 1

    print("AoC 2019 - Day 6")
    print("Parte 1:", total_orbits)

    # ---------- Parte 2 ----------
    start = parent["YOU"]
    target = parent["SAN"]

    queue = deque([(start, 0)])
    visited = {start}

    while queue:
        node, dist = queue.popleft()
        if node == target:
            print("Parte 2:", dist)
            break

        for neigh in graph[node]:
            if neigh not in visited:
                visited.add(neigh)
                queue.append((neigh, dist + 1))


if __name__ == "__main__":
    main()
