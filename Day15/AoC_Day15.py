#!/usr/bin/env python3
"""
Advent of Code 2019 - Day 15
Oxygen System
Solución completa y corregida
"""

from collections import defaultdict, deque
from copy import deepcopy


# ================= Intcode Computer =================

class Intcode:
    def __init__(self, program):
        self.mem = defaultdict(int)
        for i, v in enumerate(program):
            self.mem[i] = v
        self.ip = 0
        self.rb = 0
        self.inputs = []
        self.outputs = []
        self.halted = False

    def clone(self):
        c = Intcode([])
        c.mem = deepcopy(self.mem)
        c.ip = self.ip
        c.rb = self.rb
        return c

    def add_input(self, v):
        self.inputs.append(v)

    def run(self):
        while True:
            instr = self.mem[self.ip]
            op = instr % 100
            modes = [(instr // (10 ** (i + 2))) % 10 for i in range(3)]

            def val(i):
                if modes[i-1] == 0:
                    return self.mem[self.mem[self.ip + i]]
                elif modes[i-1] == 1:
                    return self.mem[self.ip + i]
                else:
                    return self.mem[self.rb + self.mem[self.ip + i]]

            def addr(i):
                if modes[i-1] == 0:
                    return self.mem[self.ip + i]
                else:
                    return self.rb + self.mem[self.ip + i]

            if op == 99:
                self.halted = True
                return

            elif op == 1:
                self.mem[addr(3)] = val(1) + val(2)
                self.ip += 4

            elif op == 2:
                self.mem[addr(3)] = val(1) * val(2)
                self.ip += 4

            elif op == 3:
                if not self.inputs:
                    return
                self.mem[addr(1)] = self.inputs.pop(0)
                self.ip += 2

            elif op == 4:
                self.outputs.append(val(1))
                self.ip += 2

            elif op == 5:
                self.ip = val(2) if val(1) != 0 else self.ip + 3

            elif op == 6:
                self.ip = val(2) if val(1) == 0 else self.ip + 3

            elif op == 7:
                self.mem[addr(3)] = int(val(1) < val(2))
                self.ip += 4

            elif op == 8:
                self.mem[addr(3)] = int(val(1) == val(2))
                self.ip += 4

            elif op == 9:
                self.rb += val(1)
                self.ip += 2

            else:
                raise ValueError(f"Opcode inválido: {op}")


# ================= Exploración del mapa =================

DIRS = {
    1: (0, -1),   # norte
    2: (0, 1),    # sur
    3: (-1, 0),   # oeste
    4: (1, 0),    # este
}


def explore(program):
    start_comp = Intcode(program)
    grid = {(0, 0): "."}
    q = deque([(0, 0, start_comp)])
    oxygen = None

    while q:
        x, y, comp = q.popleft()

        for d, (dx, dy) in DIRS.items():
            nx, ny = x + dx, y + dy
            if (nx, ny) in grid:
                continue

            new_comp = comp.clone()
            new_comp.add_input(d)
            new_comp.run()
            res = new_comp.outputs.pop()

            if res == 0:
                grid[(nx, ny)] = "#"
            else:
                grid[(nx, ny)] = "." if res == 1 else "O"
                q.append((nx, ny, new_comp))
                if res == 2:
                    oxygen = (nx, ny)

    return grid, oxygen


# ================= BFS =================

def shortest_path(grid, start, target):
    q = deque([(start, 0)])
    seen = {start}

    while q:
        (x, y), d = q.popleft()
        if (x, y) == target:
            return d

        for dx, dy in DIRS.values():
            n = (x + dx, y + dy)
            if n in grid and grid[n] != "#" and n not in seen:
                seen.add(n)
                q.append((n, d + 1))


def flood_fill_time(grid, start):
    q = deque([(start, 0)])
    seen = {start}
    max_dist = 0

    while q:
        (x, y), d = q.popleft()
        max_dist = max(max_dist, d)

        for dx, dy in DIRS.values():
            n = (x + dx, y + dy)
            if n in grid and grid[n] != "#" and n not in seen:
                seen.add(n)
                q.append((n, d + 1))

    return max_dist


# ================= Main =================

def main():
    with open("input.txt") as f:
        program = [int(x) for x in f.read().strip().split(",")]

    grid, oxygen = explore(program)

    print("AoC 2019 - Day 15")
    print("Parte 1:", shortest_path(grid, (0, 0), oxygen))
    print("Parte 2:", flood_fill_time(grid, oxygen))


if __name__ == "__main__":
    main()
