#!/usr/bin/env python3
"""
Advent of Code 2019 - Day 23
Category Six
Solución completa: Parte 1 y Parte 2
"""

from collections import defaultdict, deque
from copy import deepcopy

# ================== Intcode ==================

class Intcode:
    def __init__(self, program):
        self.mem = defaultdict(int, enumerate(program))
        self.ip = 0
        self.rb = 0
        self.inputs = deque()
        self.outputs = []
        self.halted = False

    def add_input(self, value):
        """Añadir valor o lista de valores a la cola de inputs"""
        if isinstance(value, (list, tuple)):
            self.inputs.extend(value)
        else:
            self.inputs.append(value)

    def run(self):
        """Ejecuta hasta que necesita input o se detiene"""
        while True:
            op = self.mem[self.ip] % 100
            modes = [(self.mem[self.ip] // 10**(i+2)) % 10 for i in range(3)]

            def val(i):
                if modes[i-1] == 0:
                    return self.mem[self.mem[self.ip+i]]
                elif modes[i-1] == 1:
                    return self.mem[self.ip+i]
                else:
                    return self.mem[self.rb + self.mem[self.ip+i]]

            def addr(i):
                if modes[i-1] == 0:
                    return self.mem[self.ip+i]
                elif modes[i-1] == 2:
                    return self.rb + self.mem[self.ip+i]
                else:
                    raise Exception("Invalid mode for writing")

            if op == 99:
                self.halted = True
                return
            elif op in (1,2,7,8):
                a, b, c = val(1), val(2), addr(3)
                if op == 1: self.mem[c] = a + b
                elif op == 2: self.mem[c] = a * b
                elif op == 7: self.mem[c] = int(a < b)
                elif op == 8: self.mem[c] = int(a == b)
                self.ip += 4
            elif op == 3:
                if self.inputs:
                    self.mem[addr(1)] = self.inputs.popleft()
                    self.ip += 2
                else:
                    return  # necesita input
            elif op == 4:
                self.outputs.append(val(1))
                self.ip += 2
            elif op in (5,6):
                if (op == 5 and val(1) != 0) or (op == 6 and val(1) == 0):
                    self.ip = val(2)
                else:
                    self.ip += 3
            elif op == 9:
                self.rb += val(1)
                self.ip += 2
            else:
                raise Exception(f"Unknown opcode {op} at {self.ip}")

# ================== Network ==================

def run_network(program, n_computers=50):
    # Inicializar computadoras
    computers = [Intcode(deepcopy(program)) for _ in range(n_computers)]
    for i, comp in enumerate(computers):
        comp.add_input(i)

    # Buffers de entrada
    queues = [deque() for _ in range(n_computers)]
    nat = None
    last_nat_y = None

    while True:
        idle = True
        for i, comp in enumerate(computers):
            # Si la cola está vacía, enviar -1
            if not queues[i]:
                comp.add_input(-1)
            else:
                while queues[i]:
                    comp.add_input(queues[i].popleft())
            comp.run()
            # Procesar salidas
            while len(comp.outputs) >= 3:
                idle = False
                dest, x, y = comp.outputs[:3]
                comp.outputs = comp.outputs[3:]
                if dest == 255:
                    if not last_nat_y:  # Parte 1
                        print("AoC 2019 - Day 23")
                        print("Parte 1:", y)
                    nat = (x, y)
                else:
                    queues[dest].append(x)
                    queues[dest].append(y)
        # Detectar red idle
        if idle and nat:
            queues[0].append(nat[0])
            queues[0].append(nat[1])
            if last_nat_y == nat[1]:
                return nat[1]  # Parte 2
            last_nat_y = nat[1]

# ================== Main ==================

def main():
    with open("input.txt") as f:
        program = [int(x) for x in f.read().split(",")]

    # Ejecutar la red
    part2_result = run_network(program)
    print("Parte 2:", part2_result)

if __name__ == "__main__":
    main()
