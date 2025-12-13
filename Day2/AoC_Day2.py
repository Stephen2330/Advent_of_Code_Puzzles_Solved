#!/usr/bin/env python3
from pathlib import Path

rows = [
    list(map(int, line.split()))
    for line in Path("input.txt").read_text().strip().splitlines()
]

# Parte 1
p1 = sum(max(r) - min(r) for r in rows)
print("Parte 1:", p1)

# Parte 2
p2 = 0
for r in rows:
    for a in r:
        for b in r:
            if a != b and a % b == 0:
                p2 += a // b
print("Parte 2:", p2)
