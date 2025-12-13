#!/usr/bin/env python3
# day14.py
from pathlib import Path
from collections import deque

# knot-hash function (AoC 2017)
def knot_hash(s):
    lengths = [ord(c) for c in s] + [17,31,73,47,23]
    a = list(range(256))
    pos = skip = 0
    for _ in range(64):
        for l in lengths:
            for i in range(l//2):
                a[(pos+i)%256], a[(pos+l-1-i)%256] = a[(pos+l-1-i)%256], a[(pos+i)%256]
            pos = (pos + l + skip) % 256
            skip += 1
    dense = []
    for i in range(0,256,16):
        x=0
        for j in range(16):
            x ^= a[i+j]
        dense.append(x)
    return ''.join(f"{x:02x}" for x in dense)

key = Path("input.txt").read_text().strip()
grid = []
for i in range(128):
    kh = knot_hash(f"{key}-{i}")
    bits = ''.join(bin(int(ch,16))[2:].zfill(4) for ch in kh)
    grid.append(bits)

# part1
used = sum(row.count('1') for row in grid)

# part2 - count regions
seen = set()
dirs = [(1,0),(-1,0),(0,1),(0,-1)]
regions = 0
for y in range(128):
    for x in range(128):
        if grid[y][x]=='1' and (x,y) not in seen:
            regions += 1
            q = deque([(x,y)]); seen.add((x,y))
            while q:
                cx, cy = q.popleft()
                for dx,dy in dirs:
                    nx, ny = cx+dx, cy+dy
                    if 0<=nx<128 and 0<=ny<128 and grid[ny][nx]=='1' and (nx,ny) not in seen:
                        seen.add((nx,ny)); q.append((nx,ny))

print("Parte 1:", used)
print("Parte 2:", regions)
