#!/usr/bin/env python3
from pathlib import Path

points = [tuple(map(int, line.split(',')))
          for line in Path("input.txt").read_text().splitlines()]

def dist(a, b):
    return sum(abs(a[i] - b[i]) for i in range(4))

seen = set()
constellations = 0

for p in points:
    if p in seen:
        continue

    stack = [p]
    seen.add(p)

    while stack:
        cur = stack.pop()
        for q in points:
            if q not in seen and dist(cur, q) <= 3:
                seen.add(q)
                stack.append(q)

    constellations += 1

print("Day 25 - Parte 1:", constellations)
