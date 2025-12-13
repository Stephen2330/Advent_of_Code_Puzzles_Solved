#!/usr/bin/env python3
# AoC 2017 - Day 25
from collections import defaultdict

# Estado inicial y pasos
state = 'A'
steps = 12302209

# Transiciones de la máquina de Turing según tu input real
rules = {
    'A': {
        0: (1, +1, 'B'),
        1: (0, -1, 'D'),
    },
    'B': {
        0: (1, +1, 'C'),
        1: (0, +1, 'F'),
    },
    'C': {
        0: (1, -1, 'C'),
        1: (1, -1, 'A'),
    },
    'D': {
        0: (0, -1, 'E'),
        1: (1, +1, 'A'),
    },
    'E': {
        0: (1, -1, 'A'),
        1: (0, +1, 'B'),
    },
    'F': {
        0: (0, +1, 'C'),
        1: (0, +1, 'E'),
    }
}

tape = defaultdict(int)
cursor = 0

for _ in range(steps):
    cur_val = tape[cursor]
    write, move, next_state = rules[state][cur_val]

    tape[cursor] = write
    cursor += move
    state = next_state

print("Diagnostic checksum:", sum(tape.values()))
