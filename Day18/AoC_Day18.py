#!/usr/bin/env python3
"""
Advent of Code 2019 - Day 18
Many-Worlds Interpretation
Solución completa optimizada (Parte 1 y Parte 2 con 4 robots)
"""

from collections import deque
import heapq

DIRS = [(0,1),(0,-1),(1,0),(-1,0)]

# ---------------- Map parsing ----------------
def parse_map(filename):
    grid = {}
    robots = []
    keys = {}
    doors = {}
    with open(filename) as f:
        for y,line in enumerate(f):
            for x,c in enumerate(line.strip()):
                grid[(x,y)] = c
                if c=='@':
                    robots.append((x,y))
                elif c.islower():
                    keys[c] = (x,y)
                elif c.isupper():
                    doors[c] = (x,y)
    return grid, robots, keys, doors

# ---------------- Precompute distances ----------------
def bfs_all_paths(grid, start):
    """Desde start, devuelve {objetivo: (dist, puertas encontradas)}"""
    queue = deque([(start,0,frozenset())])
    seen = {start}
    found = {}
    while queue:
        pos, dist, doors = queue.popleft()
        for dx,dy in DIRS:
            npos = (pos[0]+dx,pos[1]+dy)
            if npos in seen or npos not in grid: continue
            c = grid[npos]
            if c=='#': continue
            new_doors = doors | frozenset([c]) if c.isupper() else doors
            seen.add(npos)
            queue.append((npos,dist+1,new_doors))
            if c.islower():
                found[c] = (dist+1,new_doors)
    return found

def precompute_distances(grid, robots, keys):
    nodes = {**keys}
    for i,r in enumerate(robots):
        nodes[f'@{i}'] = r
    dists = {}
    for name,pos in nodes.items():
        dists[name] = bfs_all_paths(grid,pos)
    return dists

# ---------------- BFS con bitmask ----------------
def shortest_path_bitmask(dists, robots, key_order):
    n_keys = len(key_order)
    key_to_bit = {k:i for i,k in enumerate(key_order)}
    all_keys_mask = (1<<n_keys)-1

    initial = (0, tuple(f'@{i}' for i in range(len(robots))), 0)
    heap = [initial]
    seen = { (tuple(f'@{i}' for i in range(len(robots))), 0):0 }

    while heap:
        steps, positions, collected_mask = heapq.heappop(heap)
        if collected_mask == all_keys_mask:
            return steps

        for i,pos in enumerate(positions):
            for key,(dist, doors) in dists[pos].items():
                bit = key_to_bit[key]
                if collected_mask & (1<<bit): continue
                if any( not (collected_mask & (1<<key_to_bit[d.lower()])) for d in doors):
                    continue
                new_positions = list(positions)
                new_positions[i] = key
                new_collected_mask = collected_mask | (1<<bit)
                state = (tuple(new_positions), new_collected_mask)
                if state not in seen or seen[state] > steps + dist:
                    seen[state] = steps + dist
                    heapq.heappush(heap,(steps+dist, tuple(new_positions), new_collected_mask))
    return -1

# ---------------- Main ----------------
def main():
    grid, robots, keys, doors = parse_map("input.txt")
    key_order = list(keys.keys())

    # Parte 1
    dists = precompute_distances(grid, robots, keys)
    steps1 = shortest_path_bitmask(dists, robots, key_order)
    print("AoC 2019 - Day 18")
    print("Parte 1:", steps1)

    # Parte 2: 4 robots
    if len(robots)==1:
        x,y = robots[0]

        # Modificar mapa: bloque central y poner 4 robots en esquinas
        for dx in [-1,0,1]:
            for dy in [-1,0,1]:
                if dx==0 and dy==0:
                    grid[(x+dx,y+dy)] = '#'
                elif dx==0 or dy==0:
                    grid[(x+dx,y+dy)] = '#'
        new_robots = [(x-1,y-1),(x-1,y+1),(x+1,y-1),(x+1,y+1)]
        for rx,ry in new_robots:
            grid[(rx,ry)] = '@'

        dists2 = precompute_distances(grid,new_robots,keys)
        steps2 = shortest_path_bitmask(dists2, new_robots, key_order)
        print("Parte 2:", steps2)

if __name__=="__main__":
    main()
