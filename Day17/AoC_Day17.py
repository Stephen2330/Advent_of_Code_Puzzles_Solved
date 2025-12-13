#!/usr/bin/env python3
from pathlib import Path
import re

# ------------------------
# Parse input
# ------------------------
clay = set()
ymin, ymax = 10**9, 0

for line in Path("input.txt").read_text().splitlines():
    a1, v1, a2, lo, hi = re.findall(r'[xy]|\d+', line)
    v1, lo, hi = int(v1), int(lo), int(hi)
    for v in range(lo, hi + 1):
        x = v1 if a1 == 'x' else v
        y = v1 if a1 == 'y' else v
        clay.add((x, y))
        ymin = min(ymin, y)
        ymax = max(ymax, y)

# ------------------------
# Simulación
# ------------------------
spring = (500, 0)
flowing = set()
settled = set()
resolved = set()  # (x, y) filas ya procesadas

stack = [spring]

while stack:
    x, y = stack.pop()

    # caer vertical
    while y <= ymax and (x, y) not in clay and (x, y) not in settled:
        flowing.add((x, y))
        y += 1

    if y > ymax:
        continue

    y -= 1

    # expandir horizontal
    while True:
        if (x, y) in resolved:
            break
        resolved.add((x, y))

        lx = rx = x
        left_blocked = right_blocked = True

        while True:
            below = (lx - 1, y + 1)
            if (lx - 1, y) in clay:
                break
            if below not in clay and below not in settled:
                left_blocked = False
                break
            lx -= 1

        while True:
            below = (rx + 1, y + 1)
            if (rx + 1, y) in clay:
                break
            if below not in clay and below not in settled:
                right_blocked = False
                break
            rx += 1

        for xx in range(lx, rx + 1):
            flowing.add((xx, y))

        if left_blocked and right_blocked:
            for xx in range(lx, rx + 1):
                flowing.discard((xx, y))
                settled.add((xx, y))
            y -= 1
            if y < ymin:
                break
        else:
            if not left_blocked:
                stack.append((lx - 1, y))
            if not right_blocked:
                stack.append((rx + 1, y))
            break

# ------------------------
# Resultados SIN unión
# ------------------------
part1 = 0
for x, y in flowing:
    if ymin <= y <= ymax:
        part1 += 1
for x, y in settled:
    if ymin <= y <= ymax and (x, y) not in flowing:
        part1 += 1

part2 = sum(ymin <= y <= ymax for _, y in settled)

print("Parte 1:", part1)
print("Parte 2:", part2)
