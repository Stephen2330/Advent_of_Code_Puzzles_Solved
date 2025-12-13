#!/usr/bin/env python3
from pathlib import Path

a = list(map(int, Path("input.txt").read_text().split()))
seen = {}
i = 0

while tuple(a) not in seen:
    seen[tuple(a)] = i
    i += 1

    m = max(a)
    idx = a.index(m)
    a[idx] = 0
    for j in range(m):
        a[(idx + 1 + j) % len(a)] += 1

print("Parte 1:", i)
print("Parte 2:", i - seen[tuple(a)])
