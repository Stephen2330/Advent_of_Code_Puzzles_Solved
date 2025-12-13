#!/usr/bin/env python3
from pathlib import Path
import re

bots = []

for line in Path("input.txt").read_text().splitlines():
    x, y, z, r = map(int, re.findall(r'-?\d+', line))
    bots.append((x, y, z, r))

# ------------------------
# Parte 1
# ------------------------
sx, sy, sz, sr = max(bots, key=lambda b: b[3])

def manhattan(a, b):
    return abs(a[0]-b[0]) + abs(a[1]-b[1]) + abs(a[2]-b[2])

count = sum(
    manhattan((x,y,z), (sx,sy,sz)) <= sr
    for x,y,z,r in bots
)

print("Parte 1:", count)

# ------------------------
# Parte 2
# ------------------------
events = []

for x, y, z, r in bots:
    d = abs(x) + abs(y) + abs(z)
    start = max(0, d - r)
    end = d + r
    events.append((start, +1))
    events.append((end + 1, -1))

events.sort()

best = 0
current = 0
best_dist = 0

for dist, delta in events:
    current += delta
    if current > best:
        best = current
        best_dist = dist

print("Parte 2:", best_dist)
