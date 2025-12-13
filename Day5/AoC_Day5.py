#!/usr/bin/env python3
"""
AoC 2016 - Day 5: How About a Nice Game of Chess?
Lee 'input.txt' (solo una línea con el door ID)
Calcula:
- Parte 1: password secuencial
- Parte 2: password posicional
"""

from pathlib import Path
import hashlib
import sys

INPUT_FILE = "input.txt"


def md5(s: str) -> str:
    return hashlib.md5(s.encode("utf-8")).hexdigest()


def part1(door_id: str):
    password = ""
    i = 0
    while len(password) < 8:
        h = md5(door_id + str(i))
        if h.startswith("00000"):
            password += h[5]
        i += 1
    return password


def part2(door_id: str):
    password = ["_"] * 8
    filled = 0
    i = 0

    while filled < 8:
        h = md5(door_id + str(i))
        if h.startswith("00000"):
            pos_char = h[5]
            if pos_char.isdigit():
                pos = int(pos_char)
                if 0 <= pos < 8 and password[pos] == "_":
                    password[pos] = h[6]
                    filled += 1
        i += 1

    return "".join(password)


def main():
    p = Path(INPUT_FILE)
    if not p.exists():
        print(f"Error: no encontré {INPUT_FILE}")
        return

    door_id = p.read_text().strip()
    if not door_id:
        print("El input está vacío.")
        return

    print("Calculando Parte 1 (puede tardar un poco)...")
    pw1 = part1(door_id)

    print("Calculando Parte 2 (tarda más)...")
    pw2 = part2(door_id)

    print("\nAoC 2016 — Day 5: How About a Nice Game of Chess?")
    print("-------------------------------------------------")
    print("Parte 1:", pw1)
    print("Parte 2:", pw2)


if __name__ == "__main__":
    main()
