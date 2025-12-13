#!/usr/bin/env python3
from pathlib import Path
import re

lines = Path("input.txt").read_text().splitlines()
points = []

for line in lines:
    m = re.findall(r'-?\d+', line)
    x,y,vx,vy = map(int,m)
    points.append([x,y,vx,vy])

def bounds(pts):
    xs = [p[0] for p in pts]; ys=[p[1] for p in pts]
    return min(xs), max(xs), min(ys), max(ys)

t=0
while True:
    for p in points:
        p[0]+=p[2]; p[1]+=p[3]
    min_x,max_x,min_y,max_y = bounds(points)
    if max_y - min_y <10:
        break
    t+=1

# Mostrar mensaje
grid = [[' ']*(max_x-min_x+1) for _ in range(max_y-min_y+1)]
for p in points:
    grid[p[1]-min_y][p[0]-min_x]='#'

print("Día 10 - Parte 1:")
for row in grid:
    print(''.join(row))
print("Día 10 - Parte 2:", t+1)
