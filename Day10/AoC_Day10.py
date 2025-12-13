#!/usr/bin/env python3
"""
AoC 2016 - Day 10: Balance Bots
"""

from pathlib import Path
from collections import defaultdict, deque

INPUT_FILE = "input.txt"

def main():
    gives = {}
    bots = defaultdict(list)
    outputs = defaultdict(list)

    # Parse
    for line in Path(INPUT_FILE).read_text().splitlines():
        parts = line.split()
        if parts[0] == "value":
            chip = int(parts[1])
            bot = int(parts[-1])
            bots[bot].append(chip)
        else:
            bot = int(parts[1])
            gives[bot] = (
                (parts[5], int(parts[6])),
                (parts[10], int(parts[11])),
            )

    # Simulación
    q = deque([b for b in bots if len(bots[b]) == 2])
    target_bot = None

    while q:
        b = q.popleft()
        low, high = sorted(bots[b])

        if low == 17 and high == 61:
            target_bot = b

        (lt, ln), (ht, hn) = gives[b]

        bots[b] = []

        if lt == "bot":
            bots[ln].append(low)
            if len(bots[ln]) == 2:
                q.append(ln)
        else:
            outputs[ln].append(low)

        if ht == "bot":
            bots[hn].append(high)
            if len(bots[hn]) == 2:
                q.append(hn)
        else:
            outputs[hn].append(high)

    print("Parte 1:", target_bot)
    print("Parte 2:", outputs[0][0] * outputs[1][0] * outputs[2][0])

if __name__ == "__main__":
    main()
