#!/usr/bin/env python3
from pathlib import Path
import re
from collections import defaultdict

lines = Path("input.txt").read_text().splitlines()
children = defaultdict(list)
parent = {}
weight = {}

for line in lines:
    name, w = re.match(r"(\w+) \((\d+)\)", line).groups()
    weight[name] = int(w)
    if "->" in line:
        kids = line.split("->")[1].split(",")
        kids = [k.strip() for k in kids]
        children[name] = kids
        for k in kids:
            parent[k] = name

# Parte 1: raíz
root = next(n for n in weight if n not in parent)
print("Parte 1:", root)

# Parte 2
def total(n):
    return weight[n] + sum(total(c) for c in children[n])

def find_bad(n):
    if not children[n]:
        return None
    vals = [total(c) for c in children[n]]
    if len(set(vals)) == 1:
        return None
    from collections import Counter
    cnt = Counter(vals)
    bad_val = next(v for v,c in cnt.items() if c==1)
    good_val = next(v for v,c in cnt.items() if c>1)
    bad_child = children[n][vals.index(bad_val)]
    deeper = find_bad(bad_child)
    if deeper:
        return deeper
    diff = good_val - bad_val
    return weight[bad_child] + diff

print("Parte 2:", find_bad(root))
