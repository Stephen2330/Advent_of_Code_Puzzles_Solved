#!/usr/bin/env python3
"""
Advent of Code 2019 - Day 9
Sensor Boost
Solución completa: Parte 1 y Parte 2
"""

from collections import defaultdict

INPUT_FILE = "input.txt"


class IntcodeComputer:
    def __init__(self, program, inputs=None):
        self.mem = defaultdict(int)
        for i, v in enumerate(program):
            self.mem[i] = v

        self.ip = 0
        self.relative_base = 0
        self.inputs = inputs or []
        self.outputs = []
        self.halted = False

    def get_param(self, offset, mode):
        if mode == 0:      # position
            return self.mem[self.mem[self.ip + offset]]
        elif mode == 1:    # immediate
            return self.mem[self.ip + offset]
        elif mode == 2:    # relative
            return self.mem[self.relative_base + self.mem[self.ip + offset]]
        else:
            raise ValueError(f"Modo inválido: {mode}")

    def get_addr(self, offset, mode):
        if mode == 0:      # position
            return self.mem[self.ip + offset]
        elif mode == 2:    # relative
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
                    raise RuntimeError("Input requerido pero no disponible")
                dest = self.get_addr(1, modes[0])
                self.mem[dest] = self.inputs.pop(0)
                self.ip += 2

            elif opcode == 4:
                val = self.get_param(1, modes[0])
                self.outputs.append(val)
                self.ip += 2

            elif opcode == 5:  # jump-if-true
                if self.get_param(1, modes[0]) != 0:
                    self.ip = self.get_param(2, modes[1])
                else:
                    self.ip += 3

            elif opcode == 6:  # jump-if-false
                if self.get_param(1, modes[0]) == 0:
                    self.ip = self.get_param(2, modes[1])
                else:
                    self.ip += 3

            elif opcode == 9:  # adjust relative base
                self.relative_base += self.get_param(1, modes[0])
                self.ip += 2

            else:
                raise ValueError(f"Opcode inválido: {opcode}")


def main():
    with open(INPUT_FILE) as f:
        program = [int(x) for x in f.read().strip().split(",")]

    # ---------- Parte 1 ----------
    comp1 = IntcodeComputer(program, inputs=[1])
    comp1.run()
    print("AoC 2019 - Day 9")
    print("Parte 1:", comp1.outputs[-1])

    # ---------- Parte 2 ----------
    comp2 = IntcodeComputer(program, inputs=[2])
    comp2.run()
    print("Parte 2:", comp2.outputs[-1])


if __name__ == "__main__":
    main()
