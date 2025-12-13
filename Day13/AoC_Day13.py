#!/usr/bin/env python3
# day13.py
from pathlib import Path

lines = Path("input.txt").read_text().strip().splitlines()
layers = {}
for line in lines:
    d, r = map(int, line.split(": "))
    layers[d] = r

# Part1
severity = 0
for depth, rng in layers.items():
    cycle = 2*(rng-1)
    if depth % cycle == 0:
        severity += depth * rng

# Part2 - find delay where none caught
delay = 0
def caught(delay):
    for depth, rng in layers.items():
        cycle = 2*(rng-1)
        if (depth + delay) % cycle == 0:
            return True
    return False

while caught(delay):
    delay += 1

print("Parte 1:", severity)
print("Parte 2:", delay)
