#!/usr/bin/env python3
# day15_optimized.py
from pathlib import Path
import re

text = Path("input.txt").read_text().strip()
nums = list(map(int, re.findall(r"-?\d+", text)))
if len(nums) < 2:
    raise SystemExit("No encontré dos números en input.txt")
a0, b0 = nums[0], nums[1]

MOD = 2147483647
FA = 16807
FB = 48271

# ---------- Parte 1 (40_000_000 pares) ----------
a = a0
b = b0
matches = 0
mask = 0xFFFF

for _ in range(40_000_000):
    a = (a * FA) % MOD
    b = (b * FB) % MOD
    if (a & mask) == (b & mask):
        matches += 1

# ---------- Parte 2 (5_000_000 pares), con filtros ----------
matches2 = 0
a = a0
b = b0

# Encontrar siguiente valor que cumpla val % 4 == 0
def next_a(val):
    while True:
        val = (val * FA) % MOD
        if val % 4 == 0:
            return val

def next_b(val):
    while True:
        val = (val * FB) % MOD
        if val % 8 == 0:
            return val

for _ in range(5_000_000):
    a = next_a(a)
    b = next_b(b)
    if (a & mask) == (b & mask):
        matches2 += 1

print("Parte 1:", matches)
print("Parte 2:", matches2)
