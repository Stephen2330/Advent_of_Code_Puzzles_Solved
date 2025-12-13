#!/usr/bin/env python3
# day11.py
from pathlib import Path

def cube_add(a,b): return (a[0]+b[0], a[1]+b[1], a[2]+b[2])
def cube_dist(a,b=(0,0,0)): return max(abs(a[0]-b[0]), abs(a[1]-b[1]), abs(a[2]-b[2]))

steps = Path("input.txt").read_text().strip().split(',')
dirs = {
    "n":  (0,1,-1),
    "s":  (0,-1,1),
    "ne": (1,0,-1),
    "sw": (-1,0,1),
    "nw": (-1,1,0),
    "se": (1,-1,0),
}

pos = (0,0,0)
maxdist = 0
for s in steps:
    pos = cube_add(pos, dirs[s])
    d = cube_dist(pos)
    if d > maxdist: maxdist = d

print("Parte 1:", cube_dist(pos))
print("Parte 2:", maxdist)
