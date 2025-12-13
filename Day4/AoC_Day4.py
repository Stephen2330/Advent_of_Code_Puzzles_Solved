#!/usr/bin/env python3
from pathlib import Path
from collections import defaultdict
import re

logs = sorted(Path("input.txt").read_text().splitlines())
guards = defaultdict(lambda: [0]*60)

guard_id = None
sleep_min = None

for line in logs:
    if "Guard" in line:
        guard_id = int(re.search(r"#(\d+)", line).group(1))
    elif "falls asleep" in line:
        sleep_min = int(re.search(r":(\d+)", line).group(1))
    elif "wakes up" in line:
        wake_min = int(re.search(r":(\d+)", line).group(1))
        for m in range(sleep_min, wake_min):
            guards[guard_id][m] += 1

# Parte 1
guard = max(guards, key=lambda g: sum(guards[g]))
minute = guards[guard].index(max(guards[guard]))
print("Día 4 - Parte 1:", guard * minute)

# Parte 2
guard, minute, _ = max(
    ((g, m, guards[g][m]) for g in guards for m in range(60)),
    key=lambda x: x[2]
)
print("Día 4 - Parte 2:", guard * minute)
