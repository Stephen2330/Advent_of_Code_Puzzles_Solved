#!/usr/bin/env python3
# day20.py
from pathlib import Path
import re

lines = Path("input.txt").read_text().strip().splitlines()
p=[]; v=[]; a=[]
for line in lines:
    nums = list(map(int, re.findall(r"-?\d+", line)))
    p.append(tuple(nums[0:3])); v.append(tuple(nums[3:6])); a.append(tuple(nums[6:9]))

def manh(t): return sum(abs(x) for x in t)

# part1: choose min by (|a|, |v|, |p|)
best = min(range(len(p)), key=lambda i: (manh(a[i]), manh(v[i]), manh(p[i])))
print("Parte 1:", best)

# part2: simulate removing collisions
pos = list(p); vel = list(v); acc = list(a)
alive = set(range(len(p)))
for step in range(500):  # enough steps to stabilize for typical inputs
    # update
    for i in list(alive):
        vi = tuple(vel[i][j]+acc[i][j] for j in range(3))
        vel[i]=vi
        pos[i]=tuple(pos[i][j]+vi[j] for j in range(3))
    # detect collisions
    occ = {}
    for i in list(alive):
        occ.setdefault(pos[i], []).append(i)
    for k, lst in occ.items():
        if len(lst)>1:
            for ii in lst:
                alive.discard(ii)
print("Parte 2:", len(alive))
