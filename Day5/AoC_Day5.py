#!/usr/bin/env python3
from pathlib import Path

base = list(map(int, Path("input.txt").read_text().split()))

def solve(part2=False):
    a = base[:]
    i = 0
    steps = 0
    while 0 <= i < len(a):
        jump = a[i]
        if part2 and jump >= 3:
            a[i] -= 1
        else:
            a[i] += 1
        i += jump
        steps += 1
    return steps

print("Parte 1:", solve(False))
print("Parte 2:", solve(True))
