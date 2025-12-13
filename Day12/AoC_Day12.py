#!/usr/bin/env python3
"""
AoC 2016 - Day 12: Leonardo's Monorail
Ejecutor del ensamblador con instrucciones cpy, inc, dec, jnz.
Lee input.txt y muestra las respuestas de la Parte 1 y Parte 2.
"""

from pathlib import Path

INPUT_FILE = "input.txt"

def get_value(x, regs):
    """Devuelve valor: entero o el valor del registro."""
    if x.lstrip("-").isdigit():
        return int(x)
    return regs[x]

def run(program, init_c=0):
    """Ejecuta el programa y devuelve valor final de 'a'."""
    regs = {"a": 0, "b": 0, "c": init_c, "d": 0}
    ip = 0  # instruction pointer

    while 0 <= ip < len(program):
        inst = program[ip].split()

        if inst[0] == "cpy":
            x, y = inst[1], inst[2]
            if y in regs:
                regs[y] = get_value(x, regs)
            ip += 1

        elif inst[0] == "inc":
            regs[inst[1]] += 1
            ip += 1

        elif inst[0] == "dec":
            regs[inst[1]] -= 1
            ip += 1

        elif inst[0] == "jnz":
            x, y = inst[1], inst[2]
            if get_value(x, regs) != 0:
                ip += get_value(y, regs)
            else:
                ip += 1

    return regs["a"]


def main():
    raw = Path(INPUT_FILE).read_text().strip().splitlines()

    # Parte 1
    p1 = run(raw, init_c=0)
    print("Parte 1:", p1)

    # Parte 2
    p2 = run(raw, init_c=1)
    print("Parte 2:", p2)


if __name__ == "__main__":
    main()
