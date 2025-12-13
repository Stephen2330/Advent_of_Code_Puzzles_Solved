#!/usr/bin/env python3
from pathlib import Path

s = Path("input.txt").read_text().strip()

score = 0
level = 0
garbage = False
garb_count = 0

i = 0
while i < len(s):
    if s[i] == "!":
        i += 2
        continue
    if garbage:
        if s[i] == ">":
            garbage = False
        else:
            garb_count += 1
        i += 1
        continue

    if s[i] == "<":
        garbage = True
    elif s[i] == "{":
        level += 1
        score += level
    elif s[i] == "}":
        level -= 1
    i += 1

print("Parte 1:", score)
print("Parte 2:", garb_count)
