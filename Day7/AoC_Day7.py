#!/usr/bin/env python3
"""
Advent of Code 2019 - Day 7
Amplification Circuit
Solución completa: Parte 1 y Parte 2
"""

from itertools import permutations

INPUT_FILE = "input.txt"


class IntcodeComputer:
    def __init__(self, program):
        self.mem = program[:] + [0] * 10000  # memoria extra
        self.ip = 0
        self.inputs = []
        self.outputs = []
        self.halted = False

    def add_input(self, value):
        self.inputs.append(value)

    def get_param(self, offset, mode):
        if mode == 0:  # position
            return self.mem[self.mem[self.ip + offset]]
        elif mode == 1:  # immediate
            return self.mem[self.ip + offset]
        else:
            raise ValueError(f"Modo inválido: {mode}")

    def run(self):
        """
        Ejecuta hasta que:
        - produce un output
        - necesita input y no hay
        - o se detiene
        """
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
                return None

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
                    return None  # pausa esperando input
                dest = self.mem[self.ip + 1]
                self.mem[dest] = self.inputs.pop(0)
                self.ip += 2

            elif opcode == 4:
                val = self.get_param(1, modes[0])
                self.ip += 2
                return val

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


def run_chain(program, phases):
    signal = 0
    for phase in phases:
        comp = IntcodeComputer(program)
        comp.add_input(phase)
        comp.add_input(signal)
        out = None
        while not comp.halted:
            res = comp.run()
            if res is not None:
                out = res
        signal = out
    return signal


def run_feedback(program, phases):
    amps = [IntcodeComputer(program) for _ in range(5)]

    for amp, phase in zip(amps, phases):
        amp.add_input(phase)

    signal = 0
    last_output = 0

    while not amps[-1].halted:
        for amp in amps:
            amp.add_input(signal)
            out = amp.run()
            if out is not None:
                signal = out
                last_output = out

    return last_output


def main():
    with open(INPUT_FILE) as f:
        program = [int(x) for x in f.read().strip().split(",")]

    # ---------- Parte 1 ----------
    best1 = max(run_chain(program, p) for p in permutations(range(5)))
    print("AoC 2019 - Day 7")
    print("Parte 1:", best1)

    # ---------- Parte 2 ----------
    best2 = max(run_feedback(program, p) for p in permutations(range(5, 10)))
    print("Parte 2:", best2)


if __name__ == "__main__":
    main()
