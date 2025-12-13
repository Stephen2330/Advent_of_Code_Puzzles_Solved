#!/usr/bin/env python3
from pathlib import Path

s = Path("input.txt").read_text().strip()
n = len(s)

# Parte 1
p1 = sum(int(s[i]) for i in range(n) if s[i] == s[(i+1) % n])
print("Parte 1:", p1)

# Parte 2
p2 = sum(int(s[i]) for i in range(n) if s[i] == s[(i+n//2) % n])
print("Parte 2:", p2)
