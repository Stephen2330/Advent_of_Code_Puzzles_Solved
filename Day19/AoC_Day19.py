#!/usr/bin/env python3
from pathlib import Path
import math

# ------------------------------------------------------------
# Leer programa
# ------------------------------------------------------------
lines = Path("input.txt").read_text().splitlines()
ip_reg = int(lines[0].split()[-1])
program = [line.split() for line in lines[1:]]

# ------------------------------------------------------------
# Operaciones
# ------------------------------------------------------------
OPS = {
    'addr': lambda r,a,b: r[a] + r[b],
    'addi': lambda r,a,b: r[a] + b,
    'mulr': lambda r,a,b: r[a] * r[b],
    'muli': lambda r,a,b: r[a] * b,
    'banr': lambda r,a,b: r[a] & r[b],
    'bani': lambda r,a,b: r[a] & b,
    'borr': lambda r,a,b: r[a] | r[b],
    'bori': lambda r,a,b: r[a] | b,
    'setr': lambda r,a,b: r[a],
    'seti': lambda r,a,b: a,
    'gtir': lambda r,a,b: 1 if a > r[b] else 0,
    'gtri': lambda r,a,b: 1 if r[a] > b else 0,
    'gtrr': lambda r,a,b: 1 if r[a] > r[b] else 0,
    'eqir': lambda r,a,b: 1 if a == r[b] else 0,
    'eqri': lambda r,a,b: 1 if r[a] == b else 0,
    'eqrr': lambda r,a,b: 1 if r[a] == r[b] else 0,
}

# ------------------------------------------------------------
# Ejecutar programa (simulación pura)
# ------------------------------------------------------------
def run_program(registers):
    ip = 0
    regs = registers[:]

    while 0 <= ip < len(program):
        regs[ip_reg] = ip
        op, a, b, c = program[ip]
        a, b, c = int(a), int(b), int(c)
        regs[c] = OPS[op](regs, a, b)
        ip = regs[ip_reg] + 1

    return regs

# ------------------------------------------------------------
# PARTE 1
# ------------------------------------------------------------
regs_part1 = run_program([0, 0, 0, 0, 0, 0])
print("Parte 1:", regs_part1[0])

# ------------------------------------------------------------
# PARTE 2 (optimizada)
# ------------------------------------------------------------
# El programa calcula:
#   r0 = suma de divisores de N
# donde N queda guardado en el registro 5

def extract_N():
    regs = [1, 0, 0, 0, 0, 0]
    ip = 0

    # Ejecutamos solo hasta que N esté calculado
    while 0 <= ip < len(program):
        if ip == 1:   # a partir de aquí empieza el bucle O(N^2)
            break
        regs[ip_reg] = ip
        op, a, b, c = program[ip]
        a, b, c = int(a), int(b), int(c)
        regs[c] = OPS[op](regs, a, b)
        ip = regs[ip_reg] + 1

    return regs[5]

N = extract_N()

# Suma de divisores en O(sqrt(N))
result = 0
for d in range(1, int(math.sqrt(N)) + 1):
    if N % d == 0:
        result += d
        if d != N // d:
            result += N // d

print("Parte 2:", result)
