#!/usr/bin/env python3
from pathlib import Path
from collections import deque
import re

line = Path("input.txt").read_text().strip()
n_players, last_marble = map(int, re.findall(r'\d+', line))

def play(players, last):
    circle = deque([0])
    scores = [0]*players
    for marble in range(1,last+1):
        if marble % 23 ==0:
            circle.rotate(7)
            scores[marble%players] += marble + circle.pop()
            circle.rotate(-1)
        else:
            circle.rotate(-1)
            circle.append(marble)
    return max(scores)

# Parte 1
print("Día 9 - Parte 1:", play(n_players, last_marble))
# Parte 2
print("Día 9 - Parte 2:", play(n_players, last_marble*100))
