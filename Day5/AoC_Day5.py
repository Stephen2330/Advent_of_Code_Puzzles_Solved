#!/usr/bin/env python3
"""
Advent of Code 2019 - Day 5
Sunny with a Chance of Asteroids
Solución completa: Parte 1 y Parte 2
"""

INPUT_FILE = "input.txt"


class IntcodeComputer:
    def __init__(self, program, input_values=None):
        self.mem = program[:]  # copia
        self.ip = 0
        self.inputs = input_values or []
        self.outputs = []

    def get_param(self, offset, mode):
        if mode == 0:  # position
            return self.mem[self.mem[self.ip + offset]]
        elif mode == 1:  # immediate
            return self.mem[self.ip + offset]
        else:
            raise ValueError(f"Modo inválido: {mode}")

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
                break

            if opcode in (1, 2, 7, 8):
                a = self.get_param(1, modes[0])
                b = self.get_param(2, modes[1])
                dest = self.mem[self.ip + 3]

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
                    raise RuntimeError("No hay input disponible")
                dest = self.mem[self.ip + 1]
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

            else:
                raise ValueError(f"Opcode inválido: {opcode}")

        return self.outputs


def main():
    with open(INPUT_FILE) as f:
        program = [int(x) for x in f.read().strip().split(",")]

    # ---------- Parte 1 ----------
    comp1 = IntcodeComputer(program, input_values=[1])
    out1 = comp1.run()
    print("AoC 2019 - Day 5")
    print("Parte 1:", out1[-1])

    # ---------- Parte 2 ----------
    comp2 = IntcodeComputer(program, input_values=[5])
    out2 = comp2.run()
    print("Parte 2:", out2[-1])


if __name__ == "__main__":
    main()
