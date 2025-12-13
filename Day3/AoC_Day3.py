#!/usr/bin/env python3
from pathlib import Path
import re
from collections import defaultdict

claims = Path("input.txt").read_text().splitlines()
fabric = defaultdict(int)
rects = []

for line in claims:
    m = re.match(r"#(\d+) @ (\d+),(\d+): (\d+)x(\d+)", line)
    id_, x, y, w, h = map(int, m.groups())
    rects.append((id_, x, y, w, h))
    for i in range(x, x+w):
        for j in range(y, y+h):
            fabric[(i,j)] += 1

# Parte 1
overlap = sum(1 for v in fabric.values() if v > 1)
print("Día 3 - Parte 1:", overlap)

# Parte 2
for id_, x, y, w, h in rects:
    if all(fabric[(i,j)] == 1 for i in range(x, x+w) for j in range(y, y+h)):
        print("Día 3 - Parte 2:", id_)
        break
