#!/usr/bin/env python3

from pathlib import Path

polymer = Path("input.txt").read_text().strip()

def react(poly):
    stack = []
    for c in poly:
        if stack and stack[-1] != c and stack[-1].lower() == c.lower():
            stack.pop()
        else:
            stack.append(c)
    return stack

# Parte 1
reduced = react(polymer)
print("Día 5 - Parte 1:", len(reduced))

# Parte 2
units = set(polymer.lower())
min_len = min(len(react(c for c in polymer if c.lower() != u)) for u in units)
print("Día 5 - Parte 2:", min_len)
