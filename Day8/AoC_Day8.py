#!/usr/bin/env python3
"""
AoC 2016 - Day 8: Two-Factor Authentication
"""

from pathlib import Path

INPUT_FILE = "input.txt"

W = 50
H = 6

def rotate_row(screen, y, n):
    screen[y] = screen[y][-n:] + screen[y][:-n]

def rotate_col(screen, x, n):
    col = [screen[y][x] for y in range(H)]
    col = col[-n:] + col[:-n]
    for y in range(H):
        screen[y][x] = col[y]

def main():
    screen = [["." for _ in range(W)] for _ in range(H)]

    for line in Path(INPUT_FILE).read_text().splitlines():
        if line.startswith("rect"):
            A, B = map(int, line.split()[1].split("x"))
            for y in range(B):
                for x in range(A):
                    screen[y][x] = "#"

        elif line.startswith("rotate row"):
            y = int(line.split("=")[1].split()[0])
            n = int(line.split()[-1])
            rotate_row(screen, y, n)

        elif line.startswith("rotate column"):
            x = int(line.split("=")[1].split()[0])
            n = int(line.split()[-1])
            rotate_col(screen, x, n)

    # Parte 1
    on = sum(row.count("#") for row in screen)
    print("Parte 1:", on)

    # Parte 2
    print("Parte 2:")
    for row in screen:
        print("".join(row))

if __name__ == "__main__":
    main()
