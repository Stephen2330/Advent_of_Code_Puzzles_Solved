#!/usr/bin/env python3
from pathlib import Path
from collections import Counter

ids = [line.strip() for line in Path("input.txt").read_text().splitlines() if line.strip()]

# Parte 1
twos = threes = 0
for id_ in ids:
    counts = Counter(id_)
    if 2 in counts.values(): twos += 1
    if 3 in counts.values(): threes += 1
checksum = twos * threes
print("Día 2 - Parte 1:", checksum)

# Parte 2
found = False
for i, a in enumerate(ids):
    for b in ids[i+1:]:
        diffs = [(x, y) for x, y in zip(a, b) if x != y]
        if len(diffs) == 1:
            common = ''.join(x for x, y in zip(a, b) if x == y)
            print("Día 2 - Parte 2:", common)
            found = True
            break
    if found: break
