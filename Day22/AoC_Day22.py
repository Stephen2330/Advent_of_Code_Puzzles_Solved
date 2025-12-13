#!/usr/bin/env python3
from pathlib import Path
import heapq

text = Path("input.txt").read_text().strip().splitlines()
depth = int(text[0].split()[-1])
target = tuple(map(int,text[1].split()[-1].split(',')))

MOD = 20183

geo = {}
def geologic_index(x,y):
    if (x,y)==(0,0) or (x,y)==target: return 0
    elif y==0: return x*16807
    elif x==0: return y*48271
    else: return erosion_level(x-1,y)*erosion_level(x,y-1)

def erosion_level(x,y):
    if (x,y) not in geo:
        geo[(x,y)] = (geologic_index(x,y)+depth)%MOD
    return geo[(x,y)]

def region_type(x,y):
    return erosion_level(x,y)%3

# Parte 1
risk = sum(region_type(x,y) for x in range(target[0]+1) for y in range(target[1]+1))
print("Parte 1:", risk)

# Parte 2: Dijkstra
tools = ['torch','climbing','neither']
allowed = {0:['torch','climbing'],1:['climbing','neither'],2:['torch','neither']}
heap = [(0, (0,0,'torch'))]  # tiempo, (x,y,tool)
visited = set()
while heap:
    t,(x,y,tool)=heapq.heappop(heap)
    if (x,y,tool) in visited: continue
    visited.add((x,y,tool))
    if (x,y)==target and tool=='torch':
        print("Parte 2:", t)
        break
    # cambiar herramienta
    for new_tool in allowed[region_type(x,y)]:
        if new_tool!=tool:
            heapq.heappush(heap,(t+7,(x,y,new_tool)))
    # moverse
    for nx,ny in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
        if nx>=0 and ny>=0 and tool in allowed[region_type(nx,ny)]:
            heapq.heappush(heap,(t+1,(nx,ny,tool)))
