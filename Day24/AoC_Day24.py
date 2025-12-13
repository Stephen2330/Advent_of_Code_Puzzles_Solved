#!/usr/bin/env python3
# day24.py
from pathlib import Path
from collections import defaultdict

comps = []
for line in Path("input.txt").read_text().strip().splitlines():
    a,b = map(int,line.split('/')); comps.append((a,b))

used_best = set()
best_strength = 0
best_len = 0
best_strength_long = 0

def dfs(port, remaining, strength, length):
    global best_strength, best_len, best_strength_long
    if strength > best_strength: best_strength = strength
    if length > best_len:
        best_len = length
        best_strength_long = strength
    elif length == best_len and strength > best_strength_long:
        best_strength_long = strength

    for i, (a,b) in enumerate(remaining):
        if a==port or b==port:
            nxt = a if b==port else b
            newrem = remaining[:i]+remaining[i+1:]
            dfs(nxt, newrem, strength + a + b, length+1)

dfs(0, comps, 0, 0)
print("Parte 1:", best_strength)
print("Parte 2:", best_strength_long)
