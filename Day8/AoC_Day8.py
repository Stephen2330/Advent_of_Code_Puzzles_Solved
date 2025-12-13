#!/usr/bin/env python3
from pathlib import Path
from collections import defaultdict

regs = defaultdict(int)
highest = 0

for line in Path("input.txt").read_text().splitlines():
    r, op, v, _, cr, cmp, cv = line.split()
    v = int(v)
    cv = int(cv)
    if eval(f"{regs[cr]} {cmp} {cv}"):
        if op == "inc":
            regs[r] += v
        else:
            regs[r] -= v
    highest = max(highest, max(regs.values() or [0]))

print("Parte 1:", max(regs.values()))
print("Parte 2:", highest)
