#!/usr/bin/env python3
"""
Advent of Code 2019 - Day 21
Springdroid Adventure
Solución completa: Parte 1 y Parte 2
"""

from collections import defaultdict
from copy import deepcopy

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
        if isinstance(v, str):
            for c in v:
                self.inputs.append(ord(c))
        else:
            self.inputs.append(v)

    def run(self):
        while True:
            op = self.mem[self.ip] % 100
            modes = [(self.mem[self.ip] // 10 ** (i + 2)) % 10 for i in range(3)]

            def val(i):
                if modes[i-1] == 0:
                    return self.mem[self.mem[self.ip+i]]
                elif modes[i-1] == 1:
                    return self.mem[self.ip+i]
                else:
                    return self.mem[self.rb+self.mem[self.ip+i]]

            def addr(i):
                return self.mem[self.ip+i] if modes[i-1]==1 else (self.rb+self.mem[self.ip+i] if modes[i-1]==2 else self.mem[self.ip+i])

            if op==99:
                self.halted = True
                return
            elif op in (1,2,7,8):
                a,b,c = val(1), val(2), addr(3)
                if op==1:
                    self.mem[c] = a+b
                elif op==2:
                    self.mem[c] = a*b
                elif op==7:
                    self.mem[c] = int(a<b)
                elif op==8:
                    self.mem[c] = int(a==b)
                self.ip += 4
            elif op==3:
                if not self.inputs:
                    return
                self.mem[addr(1)] = self.inputs.pop(0)
                self.ip += 2
            elif op==4:
                self.outputs.append(val(1))
                self.ip += 2
            elif op in (5,6):
                if (op==5 and val(1)!=0) or (op==6 and val(1)==0):
                    self.ip = val(2)
                else:
                    self.ip += 3
            elif op==9:
                self.rb += val(1)
                self.ip += 2
            else:
                raise Exception(f"Unknown opcode {op} at {self.ip}")

# ================== Springdroid ==================

def run_robot(program, instructions):
    comp = Intcode(deepcopy(program))
    for line in instructions:
        comp.add_input(line + '\n')
    comp.run()
    # La salida puede ser ASCII o un número grande al final
    if comp.outputs[-1] > 255:
        return comp.outputs[-1]
    else:
        return ''.join(chr(c) for c in comp.outputs)

# ================== Main ==================

def main():
    with open("input.txt") as f:
        program = [int(x) for x in f.read().split(",")]

    # ---------------- Parte 1 ----------------
    # Lógica de salto simple (4 pasos)
    instructions1 = [
        "OR A J",
        "AND B J",
        "AND C J",
        "NOT J J",
        "AND D J",
        "WALK"
    ]
    result1 = run_robot(program, instructions1)
    print("AoC 2019 - Day 21")
    print("Parte 1:", result1)

    # ---------------- Parte 2 ----------------
    # Lógica de salto avanzada (4 pasos + seguridad extra)
    instructions2 = [
        "NOT A J",
        "NOT B T",
        "OR T J",
        "NOT C T",
        "OR T J",
        "AND D J",
        "NOT H T",
        "NOT T T",
        "OR E T",
        "AND T J",
        "RUN"
    ]
    result2 = run_robot(program, instructions2)
    print("Parte 2:", result2)

if __name__=="__main__":
    main()
