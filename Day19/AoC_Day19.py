#!/usr/bin/env python3
"""
Advent of Code 2019 - Day 19
Tractor Beam
Solución completa: Parte 1 y Parte 2
"""

from collections import defaultdict

# ================== Intcode ==================

class Intcode:
    def __init__(self, program):
        self.mem = defaultdict(int, enumerate(program))
        self.ip = 0
        self.rb = 0
        self.inputs = []
        self.outputs = []
        self.halted = False

    def add_input(self, v):
        self.inputs.append(v)

    def run(self):
        while True:
            op = self.mem[self.ip] % 100
            m = [(self.mem[self.ip] // (10 ** (i + 2))) % 10 for i in range(3)]

            def val(i):
                if m[i-1] == 0: return self.mem[self.mem[self.ip+i]]
                if m[i-1] == 1: return self.mem[self.ip+i]
                return self.mem[self.rb + self.mem[self.ip+i]]

            def addr(i):
                return self.mem[self.ip+i] if m[i-1] == 0 else self.rb + self.mem[self.ip+i]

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
                if not self.inputs: return
                self.mem[addr(1)] = self.inputs.pop(0)
                self.ip += 2
            elif op == 4:
                self.outputs.append(val(1))
                self.ip += 2
            elif op == 5:
                self.ip = val(2) if val(1) else self.ip + 3
            elif op == 6:
                self.ip = val(2) if not val(1) else self.ip + 3
            elif op == 7:
                self.mem[addr(3)] = int(val(1) < val(2))
                self.ip += 4
            elif op == 8:
                self.mem[addr(3)] = int(val(1) == val(2))
                self.ip += 4
            elif op == 9:
                self.rb += val(1)
                self.ip += 2

# ================== Day 19 ==================

def tractor(program, x, y):
    comp = Intcode(program[:])
    comp.add_input(x)
    comp.add_input(y)
    comp.run()
    return comp.outputs[0]

def part1(program, size=50):
    count = 0
    for y in range(size):
        for x in range(size):
            count += tractor(program, x, y)
    return count

def part2(program, ship_size=100):
    y = ship_size
    x_start = 0
    while True:
        # Encontrar el inicio del tractor en esta fila
        while tractor(program, x_start, y) == 0:
            x_start += 1
        # Comprobar si la esquina superior izquierda cabe en el tractor
        x_corner = x_start + ship_size - 1
        y_top = y - ship_size + 1
        if tractor(program, x_corner, y_top) == 1:
            return x_start * 10000 + y_top
        y += 1

# ================== Main ==================

def main():
    with open("input.txt") as f:
        program = [int(x) for x in f.read().strip().split(",")]

    print("AoC 2019 - Day 19")
    print("Parte 1:", part1(program))
    print("Parte 2:", part2(program))

if __name__=="__main__":
    main()
