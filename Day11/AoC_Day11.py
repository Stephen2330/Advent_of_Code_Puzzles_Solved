#!/usr/bin/env python3
"""
Advent of Code 2019 - Day 11
Space Police
Solución completa: Parte 1 y Parte 2
"""

from collections import defaultdict


# ------------------ Intcode Computer ------------------

class IntcodeComputer:
    def __init__(self, program):
        self.mem = defaultdict(int)
        for i, v in enumerate(program):
            self.mem[i] = v

        self.ip = 0
        self.relative_base = 0
        self.inputs = []
        self.outputs = []
        self.halted = False

    def add_input(self, value):
        self.inputs.append(value)

    def get_param(self, offset, mode):
        if mode == 0:      # position
            return self.mem[self.mem[self.ip + offset]]
        elif mode == 1:    # immediate
            return self.mem[self.ip + offset]
        elif mode == 2:    # relative
            return self.mem[self.relative_base + self.mem[self.ip + offset]]
        else:
            raise ValueError("Modo inválido")

    def get_addr(self, offset, mode):
        if mode == 0:
            return self.mem[self.ip + offset]
        elif mode == 2:
            return self.relative_base + self.mem[self.ip + offset]
        else:
            raise ValueError("Modo inválido para escritura")

    def run(self):
        while True:
            instr = self.mem[self.ip]
            opcode = instr % 100
            modes = [
                (instr // 100) % 10,
                (instr // 1000) % 10,
                (instr // 10000) % 10,
            ]

            if opcode == 99:
                self.halted = True
                return

            if opcode in (1, 2, 7, 8):
                a = self.get_param(1, modes[0])
                b = self.get_param(2, modes[1])
                dest = self.get_addr(3, modes[2])

                if opcode == 1:
                    self.mem[dest] = a + b
                elif opcode == 2:
                    self.mem[dest] = a * b
                elif opcode == 7:
                    self.mem[dest] = int(a < b)
                elif opcode == 8:
                    self.mem[dest] = int(a == b)

                self.ip += 4

            elif opcode == 3:
                if not self.inputs:
                    return  # esperar input
                dest = self.get_addr(1, modes[0])
                self.mem[dest] = self.inputs.pop(0)
                self.ip += 2

            elif opcode == 4:
                self.outputs.append(self.get_param(1, modes[0]))
                self.ip += 2

            elif opcode == 5:
                if self.get_param(1, modes[0]) != 0:
                    self.ip = self.get_param(2, modes[1])
                else:
                    self.ip += 3

            elif opcode == 6:
                if self.get_param(1, modes[0]) == 0:
                    self.ip = self.get_param(2, modes[1])
                else:
                    self.ip += 3

            elif opcode == 9:
                self.relative_base += self.get_param(1, modes[0])
                self.ip += 2

            else:
                raise ValueError(f"Opcode inválido: {opcode}")


# ------------------ Robot Painter ------------------

def run_robot(program, start_color):
    computer = IntcodeComputer(program)

    panels = defaultdict(int)
    x = y = 0
    direction = 0  # 0=up,1=right,2=down,3=left
    panels[(0, 0)] = start_color

    dx = [0, 1, 0, -1]
    dy = [-1, 0, 1, 0]

    while not computer.halted:
        # Input: color actual
        computer.add_input(panels[(x, y)])
        computer.run()

        if len(computer.outputs) < 2:
            break

        paint = computer.outputs.pop(0)
        turn = computer.outputs.pop(0)

        # Pintar
        panels[(x, y)] = paint

        # Girar
        if turn == 0:
            direction = (direction - 1) % 4
        else:
            direction = (direction + 1) % 4

        # Avanzar
        x += dx[direction]
        y += dy[direction]

    return panels


def print_panels(panels):
    xs = [x for x, _ in panels]
    ys = [y for _, y in panels]

    min_x, max_x = min(xs), max(xs)
    min_y, max_y = min(ys), max(ys)

    for y in range(min_y, max_y + 1):
        row = ""
        for x in range(min_x, max_x + 1):
            row += "█" if panels[(x, y)] == 1 else " "
        print(row)


# ------------------ Main ------------------

def main():
    with open("input.txt") as f:
        program = [int(x) for x in f.read().strip().split(",")]

    # ---------- Parte 1 ----------
    panels1 = run_robot(program, start_color=0)
    print("AoC 2019 - Day 11")
    print("Parte 1:", len(panels1))

    # ---------- Parte 2 ----------
    panels2 = run_robot(program, start_color=1)
    print("Parte 2:")
    print_panels(panels2)


if __name__ == "__main__":
    main()
