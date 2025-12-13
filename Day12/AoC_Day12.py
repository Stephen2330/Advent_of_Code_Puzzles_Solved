#!/usr/bin/env python3
# day12.py
from pathlib import Path
from collections import defaultdict, deque

lines = Path("input.txt").read_text().strip().splitlines()
g = defaultdict(list)
for line in lines:
    a, rest = line.split(" <-> ")
    a = int(a)
    for b in rest.split(", "):
        g[a].append(int(b))

def bfs(start):
    q = deque([start]); seen = {start}
    while q:
        u = q.popleft()
        for v in g[u]:
            if v not in seen:
                seen.add(v); q.append(v)
    return seen

part1 = len(bfs(0))
seen_all = set()
groups = 0
for node in g:
    if node not in seen_all:
        comp = bfs(node)
        seen_all |= comp
        groups += 1

print("Parte 1:", part1)
print("Parte 2:", groups)
