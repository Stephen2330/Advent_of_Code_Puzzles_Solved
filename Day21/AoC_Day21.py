#!/usr/bin/env python3
# day21.py
from pathlib import Path
from collections import defaultdict

def rotations_and_flips(s):
    # s is tuple of strings (rows)
    res = set()
    grid = [list(r) for r in s]
    def totuple(g): return tuple(''.join(row) for row in g)
    g = grid
    for _ in range(4):
        res.add(totuple(g))
        # flip horizontally
        res.add(totuple([row[::-1] for row in g]))
        # rotate 90
        g = [list(r) for r in zip(*g[::-1])]
    return res

rules = {}
for line in Path("input.txt").read_text().strip().splitlines():
    a,b = line.split(" => ")
    a_rows = tuple(a.split('/')); b_rows = tuple(b.split('/'))
    for pat in rotations_and_flips(a_rows):
        rules[pat] = b_rows

grid = (".#.","..#","###")
def step(grid):
    n = len(grid)
    if n % 2 == 0: size=2
    else: size=3
    parts = []
    for i in range(0, n, size):
        row_parts = []
        for j in range(0, n, size):
            block = tuple(grid[i+k][j:j+size] for k in range(size))
            row_parts.append(rules[block])
        parts.append(row_parts)
    # recombine
    new_rows=[]
    for block_row in parts:
        for k in range(len(block_row[0])):
            new_rows.append(''.join(br[k] for br in block_row))
    return tuple(new_rows)

g = grid
for _ in range(5): g = step(g)
print("Parte 1:", sum(row.count('#') for row in g))

for _ in range(5,18):
    g = step(g)
print("Parte 2:", sum(row.count('#') for row in g))
