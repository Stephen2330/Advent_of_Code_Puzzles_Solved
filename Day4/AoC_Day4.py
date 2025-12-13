#!/usr/bin/env python3
from pathlib import Path

lines = Path("input.txt").read_text().strip().splitlines()

# Parte 1
p1 = 0
for line in lines:
    words = line.split()
    if len(words) == len(set(words)):
        p1 += 1
print("Parte 1:", p1)

# Parte 2
p2 = 0
for line in lines:
    words = [''.join(sorted(w)) for w in line.split()]
    if len(words) == len(set(words)):
        p2 += 1
print("Parte 2:", p2)
