#!/usr/bin/env python3
"""
AoC 2016 - Day 3: Squares With Three Sides
Lee input.txt y calcula cuántos triángulos válidos hay (Parte 1 y Parte 2).
"""

from pathlib import Path

INPUT_FILE = "input.txt"


def is_triangle(a, b, c):
    return (
        a + b > c and
        a + c > b and
        b + c > a
    )


def main():
    path = Path(INPUT_FILE)
    if not path.exists():
        print(f"Error: no encontré {INPUT_FILE}")
        return

    lines = []
    for line in path.read_text().splitlines():
        if line.strip():
            nums = list(map(int, line.split()))
            if len(nums) == 3:
                lines.append(nums)

    # ------------------------
    # Parte 1: por filas
    # ------------------------
    part1 = 0
    for a, b, c in lines:
        if is_triangle(a, b, c):
            part1 += 1

    # ------------------------
    # Parte 2: por columnas
    # ------------------------
    part2 = 0
    # Procesar cada 3 líneas
    for i in range(0, len(lines), 3):
        block = lines[i:i+3]
        # Asegurar que hay 3 líneas
        if len(block) < 3:
            break
        # Columnas → triángulos
        for col in range(3):
            a, b, c = block[0][col], block[1][col], block[2][col]
            if is_triangle(a, b, c):
                part2 += 1

    print("AoC 2016 — Day 3: Squares With Three Sides")
    print("------------------------------------------")
    print(f"Parte 1: Triángulos válidos = {part1}")
    print(f"Parte 2: Triángulos válidos = {part2}")


if __name__ == "__main__":
    main()
