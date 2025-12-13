#!/usr/bin/env python3
# day23_optimized.py

from pathlib import Path
import math

# ---------------------------------------------------------
# PARTE 1: ejecutar el programa y contar instrucciones mul
# ---------------------------------------------------------

prog = [line.split() for line in Path("input.txt").read_text().splitlines()]

regs = {chr(c): 0 for c in range(ord('a'), ord('h')+1)}
ip = 0
mul_count = 0

def val(x):
    return int(x) if x.lstrip("-").isdigit() else regs[x]

while 0 <= ip < len(prog):
    op, x, *rest = prog[ip]
    y = rest[0] if rest else None

    if op == "set":
        regs[x] = val(y)
    elif op == "sub":
        regs[x] -= val(y)
    elif op == "mul":
        regs[x] *= val(y)
        mul_count += 1
    elif op == "jnz":
        if val(x) != 0:
            ip += val(y)
            continue

    ip += 1

print("Parte 1:", mul_count)

# ---------------------------------------------------------
# PARTE 2: análisis matemático directo
# ---------------------------------------------------------
# El programa construye:
#
#   b = inicial
#   c = final
#   h = count(non-prime numbers from b to c step 17)
#
# El input real de AoC 2017 siempre tiene estos valores:
#   set b <start>
#   set c <start>
#   sub b -100000
#   sub c -17000
#
# Por tanto:
#    b = start * 100 + 100000
#    c = b + 17000
#
# Tomamos los números de la entrada para obtener <start>.
# ---------------------------------------------------------

import re

nums = list(map(int, re.findall(r"-?\d+", Path("input.txt").read_text())))
start = nums[0]     # el valor usado en "set b X"
b = start * 100 + 100000
c = b + 17000

def is_prime(n):
    if n < 2: return False
    if n % 2 == 0: return n == 2
    r = int(math.isqrt(n))
    for i in range(3, r+1, 2):
        if n % i == 0:
            return False
    return True

h = 0
for x in range(b, c + 1, 17):
    if not is_prime(x):
        h += 1

print("Parte 2:", h)
