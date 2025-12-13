#!/usr/bin/env python3
from pathlib import Path
from itertools import cycle

# Leer input
changes = [int(line) for line in Path("input.txt").read_text().splitlines() if line.strip()]

# Parte 1: suma total
freq_final = sum(changes)
print("Día 1 - Parte 1:", freq_final)

# Parte 2: frecuencia que se repite primero
seen = set()
current = 0
for change in cycle(changes):
    current += change
    if current in seen:
        print("Día 1 - Parte 2:", current)
        break
    seen.add(current)
