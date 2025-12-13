#!/usr/bin/env python3
from pathlib import Path
from collections import Counter

coords = [tuple(map(int, line.split(', '))) for line in Path("input.txt").read_text().splitlines()]
xs = [x for x,_ in coords]
ys = [y for _,y in coords]

min_x, max_x = min(xs), max(xs)
min_y, max_y = min(ys), max(ys)

# Parte 1
area = Counter()
infinite = set()

for x in range(min_x-1, max_x+2):
    for y in range(min_y-1, max_y+2):
        dists = [abs(x-cx)+abs(y-cy) for cx,cy in coords]
        min_dist = min(dists)
        if dists.count(min_dist) == 1:
            idx = dists.index(min_dist)
            area[idx] += 1
            if x==min_x-1 or x==max_x+1 or y==min_y-1 or y==max_y+1:
                infinite.add(idx)

finite_areas = {idx: sz for idx, sz in area.items() if idx not in infinite}
print("Día 6 - Parte 1:", max(finite_areas.values()))

# Parte 2
limit = 10000
safe_region = sum(
    1 for x in range(min_x-1000, max_x+1000)
          for y in range(min_y-1000, max_y+1000)
          if sum(abs(x-cx)+abs(y-cy) for cx,cy in coords) < limit
)
print("Día 6 - Parte 2:", safe_region)
