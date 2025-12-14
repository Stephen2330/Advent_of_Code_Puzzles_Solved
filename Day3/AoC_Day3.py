#!/usr/bin/env python3
"""
Advent of Code 2019 - Day 3
Crossed Wires
Solución completa: Parte 1 y Parte 2
"""

INPUT_FILE = "input.txt"


def trace_wire(path):
    """
    Recorre el cable y retorna un diccionario:
    {(x, y): pasos_para_llegar}
    """
    x = y = 0
    steps = 0
    visited = {}

    for instr in path.split(","):
        direction = instr[0]
        distance = int(instr[1:])

        dx, dy = 0, 0
        if direction == "R":
            dx = 1
        elif direction == "L":
            dx = -1
        elif direction == "U":
            dy = 1
        elif direction == "D":
            dy = -1
        else:
            raise ValueError(f"Dirección inválida: {direction}")

        for _ in range(distance):
            x += dx
            y += dy
            steps += 1

            # Guardar solo la primera vez que se visita
            if (x, y) not in visited:
                visited[(x, y)] = steps

    return visited


def main():
    with open(INPUT_FILE) as f:
        wire1, wire2 = f.read().strip().splitlines()

    path1 = trace_wire(wire1)
    path2 = trace_wire(wire2)

    intersections = set(path1.keys()) & set(path2.keys())

    # ---------- Parte 1 ----------
    part1 = min(abs(x) + abs(y) for (x, y) in intersections)

    # ---------- Parte 2 ----------
    part2 = min(path1[p] + path2[p] for p in intersections)

    print("AoC 2019 - Day 3")
    print(f"Parte 1: {part1}")
    print(f"Parte 2: {part2}")


if __name__ == "__main__":
    main()
