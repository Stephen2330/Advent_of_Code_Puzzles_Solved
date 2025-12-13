#!/usr/bin/env python3
"""
AoC 2016 - Day 13: A Maze of Twisty Little Cubicles
BFS para parte 1 y parte 2.
Lee input.txt que contiene solo el FAVORITE_NUMBER.
"""

from collections import deque
from pathlib import Path

INPUT_FILE = "input.txt"

def is_open(x, y, fav):
    """True si (x,y) es espacio abierto; False si es pared."""
    if x < 0 or y < 0:
        return False
    v = x*x + 3*x + 2*x*y + y + y*y + fav
    return bin(v).count("1") % 2 == 0

def bfs_shortest_path(fav, target=(31, 39)):
    """BFS desde (1,1) hasta target. Devuelve distancia mínima."""
    q = deque()
    q.append(((1, 1), 0))
    seen = {(1, 1)}

    while q:
        (x, y), d = q.popleft()
        if (x, y) == target:
            return d

        for dx, dy in [(1,0),(-1,0),(0,1),(0,-1)]:
            nx, ny = x + dx, y + dy
            if is_open(nx, ny, fav) and (nx, ny) not in seen:
                seen.add((nx, ny))
                q.append(((nx, ny), d+1))
    return None

def bfs_reachable_50(fav):
    """Cuántas posiciones distintas se pueden visitar en ≤ 50 pasos."""
    q = deque()
    q.append(((1, 1), 0))
    seen = {(1, 1)}

    while q:
        (x, y), d = q.popleft()
        if d == 50:
            continue
        for dx, dy in [(1,0),(-1,0),(0,1),(0,-1)]:
            nx, ny = x + dx, y + dy
            if is_open(nx, ny, fav) and (nx, ny) not in seen:
                seen.add((nx, ny))
                q.append(((nx, ny), d+1))
    return len(seen)

def main():
    fav = int(Path(INPUT_FILE).read_text().strip())

    p1 = bfs_shortest_path(fav)
    p2 = bfs_reachable_50(fav)

    print("Parte 1:", p1)
    print("Parte 2:", p2)

if __name__ == "__main__":
    main()
