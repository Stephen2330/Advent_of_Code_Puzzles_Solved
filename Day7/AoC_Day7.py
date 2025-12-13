#!/usr/bin/env python3
from pathlib import Path
import re

lines = Path("input.txt").read_text().splitlines()

# Construir dependencias: {paso: set(pasos que deben completarse antes)}
deps = {}
all_steps = set()

for line in lines:
    a,b = re.match(r'Step (\w) must be finished before step (\w) can begin', line).groups()
    deps.setdefault(b,set()).add(a)
    all_steps.update([a,b])

# Parte 1
steps_done = ''
pending = set(all_steps)

while pending:
    # pasos disponibles: los que no tienen prerequisitos pendientes
    available = sorted([s for s in pending if s not in deps or deps[s].issubset(steps_done)])
    step = available[0]
    steps_done += step
    pending.remove(step)

print("Día 7 - Parte 1:", steps_done)

# Parte 2
import heapq

time_per_step = 60
workers = 5
t = 0
pending = set(all_steps)
in_progress = []
done = set()

while pending or in_progress:
    # asignar trabajos
    available = sorted([s for s in pending if s not in deps or deps[s].issubset(done)])
    while available and len(in_progress) < workers:
        s = available.pop(0)
        finish_time = t + time_per_step + ord(s)-ord('A') + 1
        heapq.heappush(in_progress, (finish_time, s))
        pending.remove(s)

    # avanzar hasta que termine el siguiente
    finish_time, finished_step = heapq.heappop(in_progress)
    t = finish_time
    done.add(finished_step)

print("Día 7 - Parte 2:", t)
