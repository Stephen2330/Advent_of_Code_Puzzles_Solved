#!/usr/bin/env python3
from pathlib import Path
from collections import defaultdict

grid = [list(line.strip()) for line in Path("input.txt").read_text().splitlines()]
H, W = len(grid), len(grid[0])

def step(grid):
    new_grid = [[c for c in row] for row in grid]
    for y in range(H):
        for x in range(W):
            counts = defaultdict(int)
            for dy in (-1,0,1):
                for dx in (-1,0,1):
                    if dy==0 and dx==0: continue
                    ny,nx = y+dy,x+dx
                    if 0<=ny<H and 0<=nx<W:
                        counts[grid[ny][nx]] += 1
            c = grid[y][x]
            if c == '.' and counts['|']>=3:
                new_grid[y][x] = '|'
            elif c == '|' and counts['#']>=3:
                new_grid[y][x] = '#'
            elif c == '#' and not(counts['#']>=1 and counts['|']>=1):
                new_grid[y][x] = '.'
    return new_grid

def resource_value(grid):
    trees = sum(row.count('|') for row in grid)
    lumber = sum(row.count('#') for row in grid)
    return trees * lumber

# Parte 1
g = [row[:] for row in grid]
for _ in range(10):
    g = step(g)
print("Parte 1:", resource_value(g))

# Parte 2 (detect ciclo)
seen = {}
g = [row[:] for row in grid]
target = 1_000_000_000
for t in range(target):
    key = tuple(tuple(row) for row in g)
    if key in seen:
        cycle_len = t - seen[key]
        remaining = (target - t) % cycle_len
        for _ in range(remaining):
            g = step(g)
        break
    seen[key] = t
    g = step(g)
print("Parte 2:", resource_value(g))
