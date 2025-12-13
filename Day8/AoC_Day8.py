#!/usr/bin/env python3
from pathlib import Path

data = list(map(int, Path("input.txt").read_text().split()))
idx = 0

def parse():
    global idx
    n_child = data[idx]; idx+=1
    n_meta = data[idx]; idx+=1
    children = [parse() for _ in range(n_child)]
    meta = data[idx:idx+n_meta]; idx+=n_meta
    return (children, meta)

root = parse()

# Parte 1
def sum_meta(node):
    children, meta = node
    return sum(meta) + sum(sum_meta(c) for c in children)

print("Día 8 - Parte 1:", sum_meta(root))

# Parte 2
def value(node):
    children, meta = node
    if not children: return sum(meta)
    val = 0
    for m in meta:
        if 1 <= m <= len(children):
            val += value(children[m-1])
    return val

print("Día 8 - Parte 2:", value(root))
