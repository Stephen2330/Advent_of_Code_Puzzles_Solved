#!/usr/bin/env python3
# day22.py
from pathlib import Path
from collections import defaultdict

lines = Path("input.txt").read_text().strip().splitlines()
mid = len(lines)//2
grid = defaultdict(lambda: '.')
for y,row in enumerate(lines):
    for x,ch in enumerate(row):
        grid[(x,y)] = ch

# center
cx = len(lines[0])//2; cy = len(lines)//2
x,y = cx,cy
dirs = [(0,-1),(1,0),(0,1),(-1,0)]
d = 0

# Part1
g1 = grid.copy()
x,y,cnt,d = cx,cy,0,0
for _ in range(10000):
    if g1[(x,y)] == '#':
        d = (d+1)%4
        g1[(x,y)] = '.'
    else:
        d = (d-1)%4
        g1[(x,y)] = '#'; cnt += 1
    dx,dy = dirs[d]; x+=dx; y+=dy

# Part2
g2 = grid.copy()
x,y = cx,cy; d=0; cnt2=0
for _ in range(10_000_00): pass
# correct bursts = 10_000_000
for _ in range(10_000_000):
    state = g2[(x,y)]
    if state == '.':
        d = (d-1)%4
        g2[(x,y)] = 'W'
    elif state == 'W':
        g2[(x,y)] = '#'; cnt2 += 1
    elif state == '#':
        d = (d+1)%4
        g2[(x,y)] = 'F'
    elif state == 'F':
        d = (d+2)%4
        g2[(x,y)] = '.'
    dx,dy = dirs[d]; x+=dx; y+=dy

print("Parte 1:", cnt)
print("Parte 2:", cnt2)
