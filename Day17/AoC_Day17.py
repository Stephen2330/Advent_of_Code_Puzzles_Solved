#!/usr/bin/env python3
# day17.py
from pathlib import Path

step = int(Path("input.txt").read_text().strip())

# Part1
buf = [0]
pos = 0
for i in range(1,2018):
    pos = (pos + step) % len(buf) + 1
    buf.insert(pos, i)
print("Parte 1:", buf[(pos+1) % len(buf)])

# Part2 optimized
pos = 0
val_after0 = None
for i in range(1,50_000_001):
    pos = (pos + step) % i + 1
    if pos == 1:
        val_after0 = i
print("Parte 2:", val_after0)
