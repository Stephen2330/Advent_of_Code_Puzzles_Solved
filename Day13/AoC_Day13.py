# AoC 2020 - Day 13: Shuttle Search

from functools import reduce

with open("input.txt") as f:
    timestamp = int(f.readline())
    buses = f.readline().strip().split(',')

# Parte 1
bus_ids = [int(b) for b in buses if b!='x']
waits = [(b, b - timestamp % b) for b in bus_ids]
bus, wait = min(waits, key=lambda x: x[1])
print("Day 13 - Parte 1:", bus*wait)

# Parte 2: usar método iterativo para congruencias
offsets = [(int(b), i) for i,b in enumerate(buses) if b!='x']
t, step = 0,1
for bus, offset in offsets:
    while (t+offset)%bus != 0:
        t += step
    step *= bus
print("Day 13 - Parte 2:", t)
