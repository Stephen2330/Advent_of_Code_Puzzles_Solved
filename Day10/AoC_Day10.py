#!/usr/bin/env python3
from pathlib import Path

raw = Path("input.txt").read_text().strip()
nums = list(map(int, raw.split(",")))

# Parte 1
a = list(range(256))
pos = 0
skip = 0

def rev(a, start, length):
    n = len(a)
    for i in range(length//2):
        a[(start+i)%n], a[(start+length-1-i)%n] = a[(start+length-1-i)%n], a[(start+i)%n]

for l in nums:
    rev(a, pos, l)
    pos = (pos + l + skip) % 256
    skip += 1

print("Parte 1:", a[0] * a[1])

# Parte 2
lengths = list(map(ord, raw)) + [17,31,73,47,23]
a = list(range(256))
pos = 0
skip = 0

for _ in range(64):
    for l in lengths:
        rev(a, pos, l)
        pos = (pos + l + skip) % 256
        skip += 1

dense = []
for i in range(0,256,16):
    x = 0
    for j in range(16):
        x ^= a[i+j]
    dense.append(x)

print("Parte 2:", ''.join(f"{x:02x}" for x in dense))
