#!/usr/bin/env python3
from pathlib import Path
import re
from copy import deepcopy

# ------------------------
# Definición de operaciones
# ------------------------
def addr(a, b, c, r): r[c] = r[a] + r[b]
def addi(a, b, c, r): r[c] = r[a] + b
def mulr(a, b, c, r): r[c] = r[a] * r[b]
def muli(a, b, c, r): r[c] = r[a] * b
def banr(a, b, c, r): r[c] = r[a] & r[b]
def bani(a, b, c, r): r[c] = r[a] & b
def borr(a, b, c, r): r[c] = r[a] | r[b]
def bori(a, b, c, r): r[c] = r[a] | b
def setr(a, b, c, r): r[c] = r[a]
def seti(a, b, c, r): r[c] = a
def gtir(a, b, c, r): r[c] = 1 if a > r[b] else 0
def gtri(a, b, c, r): r[c] = 1 if r[a] > b else 0
def gtrr(a, b, c, r): r[c] = 1 if r[a] > r[b] else 0
def eqir(a, b, c, r): r[c] = 1 if a == r[b] else 0
def eqri(a, b, c, r): r[c] = 1 if r[a] == b else 0
def eqrr(a, b, c, r): r[c] = 1 if r[a] == r[b] else 0

operations = {
    "addr": addr, "addi": addi,
    "mulr": mulr, "muli": muli,
    "banr": banr, "bani": bani,
    "borr": borr, "bori": bori,
    "setr": setr, "seti": seti,
    "gtir": gtir, "gtri": gtri, "gtrr": gtrr,
    "eqir": eqir, "eqri": eqri, "eqrr": eqrr
}

# ------------------------
# Leer input
# ------------------------
lines = Path("input.txt").read_text().splitlines()

samples = []
program = []

i = 0
while i < len(lines):
    if lines[i].startswith("Before"):
        before = list(map(int, re.findall(r"\d+", lines[i])))
        inst = list(map(int, lines[i+1].split()))
        after = list(map(int, re.findall(r"\d+", lines[i+2])))
        samples.append((before, inst, after))
        i += 3
    elif lines[i].strip() == "":
        i += 1
    else:
        break

program = [list(map(int, line.split())) for line in lines[i:] if line.strip()]

# ------------------------
# Parte 1
# ------------------------
count_3_or_more = 0
opcode_possibilities = {}

for before, inst, after in samples:
    opcode = inst[0]
    matches = []
    for name, func in operations.items():
        r = before[:]
        func(inst[1], inst[2], inst[3], r)
        if r == after:
            matches.append(name)
    if len(matches) >= 3:
        count_3_or_more += 1
    opcode_possibilities.setdefault(opcode, set(matches))
    opcode_possibilities[opcode] &= set(matches)

print("Día 16 - Parte 1:", count_3_or_more)

# ------------------------
# Resolver mapeo de opcodes
# ------------------------
resolved = {}
while opcode_possibilities:
    determined = [(k, next(iter(v))) for k, v in opcode_possibilities.items() if len(v) == 1]
    for opcode, op in determined:
        resolved[opcode] = op
        del opcode_possibilities[opcode]
        for v in opcode_possibilities.values():
            v.discard(op)

# ------------------------
# Parte 2
# ------------------------
registers = [0, 0, 0, 0]
for inst in program:
    op_name = resolved[inst[0]]
    operations[op_name](inst[1], inst[2], inst[3], registers)

print("Día 16 - Parte 2:", registers[0])
