#!/usr/bin/env python3
"""
Advent of Code 2019 - Day 13
Care Package
Solución completa: Parte 1 y Parte 2
"""

from collections import defaultdict

# ---------- Intcode ----------

class IntcodeComputer:
    def __init__(self, program):
        self.mem = defaultdict(int)
        for i, v in enumerate(program):
            self.mem[i] = v
        self.ip = 0
        self.rb = 0
        self.inputs = []
        self.outputs = []
        self.halted = False

    def add_input(self, v):
        self.inputs.append(v)

    def get(self, off, mode):
        if mode == 0:
            return self.mem[self.mem[self.ip + off]]
        if mode == 1:
            return self.mem[self.ip + off]
        if mode == 2:
            return self.mem[self.rb + self.mem[self.ip + off]]

    def addr(self, off, mode):
        if mode == 0:
            return self.mem[self.ip + off]
        if mode == 2:
            return self.rb + self.mem[self.ip + off]

    def run(self):
        while True:
            instr = self.mem[self.ip]
            op = instr % 100
            m = [(instr // 100) % 10, (instr // 1000) % 10, (instr // 10000) % 10]

            if op == 99:
                self.halted = True
                return

            if op in (1, 2, 7, 8):
                a = self.get(1, m[0])
                b = self.get(2, m[1])
                d = self.addr(3, m[2])
                if op == 1: self.mem[d] = a + b
                if op == 2: self.mem[d] = a * b
                if op == 7: self.mem[d] = int(a < b)
                if op == 8: self.mem[d] = int(a == b)
                self.ip += 4

            elif op == 3:
                if not self.inputs:
                    return
                self.mem[self.addr(1, m[0])] = self.inputs.pop(0)
                self.ip += 2

            elif op == 4:
                self.outputs.append(self.get(1, m[0]))
                self.ip += 2

            elif op == 5:
                self.ip = self.get(2, m[1]) if self.get(1, m[0]) else self.ip + 3

            elif op == 6:
                self.ip = self.get(2, m[1]) if not self.get(1, m[0]) else self.ip + 3

            elif op == 9:
                self.rb += self.get(1, m[0])
                self.ip += 2


# ---------- Main ----------

def main():
    with open("input.txt") as f:
        program = [int(x) for x in f.read().strip().split(",")]

    # ---------- Parte 1 ----------
    comp = IntcodeComputer(program)
    comp.run()

    blocks = 0
    for i in range(0, len(comp.outputs), 3):
        if comp.outputs[i + 2] == 2:
            blocks += 1

    print("AoC 2019 - Day 13")
    print("Parte 1:", blocks)

    # ---------- Parte 2 ----------
    program[0] = 2
    comp = IntcodeComputer(program)

    paddle_x = ball_x = 0
    score = 0

    while not comp.halted:
        comp.run()
        out = comp.outputs
        comp.outputs = []

        for i in range(0, len(out), 3):
            x, y, t = out[i:i+3]
            if x == -1:
                score = t
            elif t == 3:
                paddle_x = x
            elif t == 4:
                ball_x = x

        comp.add_input((ball_x > paddle_x) - (ball_x < paddle_x))

    print("Parte 2:", score)


if __name__ == "__main__":
    main()
