#!/usr/bin/env python3
"""
AoC 2016 - Day 2: Bathroom Security
Lee 'input.txt' y calcula los códigos de baño para la Parte 1 y Parte 2.
"""

from pathlib import Path

INPUT_FILE = "input.txt"

def read_input():
    p = Path(INPUT_FILE)
    if not p.exists():
        raise FileNotFoundError(f"No se encontró {INPUT_FILE}")
    lines = [line.strip() for line in p.read_text().splitlines() if line.strip()]
    return lines

def part1(lines):
    # Teclado 3x3 con coordenadas (row, col)
    keypad = [
        ["1","2","3"],
        ["4","5","6"],
        ["7","8","9"]
    ]
    r, c = 1, 1  # inicia en 5

    code = ""

    for line in lines:
        for ch in line:
            if ch == "U" and r > 0:
                r -= 1
            elif ch == "D" and r < 2:
                r += 1
            elif ch == "L" and c > 0:
                c -= 1
            elif ch == "R" and c < 2:
                c += 1
        code += keypad[r][c]
    return code

def part2(lines):
    # Teclado romboide
    keypad = {
        (0,2): "1",
        (1,1): "2", (1,2): "3", (1,3): "4",
        (2,0): "5", (2,1): "6", (2,2): "7", (2,3): "8", (2,4): "9",
        (3,1): "A", (3,2): "B", (3,3): "C",
        (4,2): "D"
    }

    # posición inicial (la de "5")
    r, c = 2, 0

    code = ""

    moves = {
        "U": (-1, 0),
        "D": (1, 0),
        "L": (0, -1),
        "R": (0, 1)
    }

    for line in lines:
        for ch in line:
            dr, dc = moves[ch]
            nr, nc = r + dr, c + dc
            if (nr, nc) in keypad:
                r, c = nr, nc
        code += keypad[(r,c)]

    return code

def main():
    lines = read_input()
    code1 = part1(lines)
    code2 = part2(lines)

    print("AoC 2016 — Day 2: Bathroom Security")
    print("----------------------------------")
    print("Código Parte 1 =", code1)
    print("Código Parte 2 =", code2)

if __name__ == "__main__":
    main()
