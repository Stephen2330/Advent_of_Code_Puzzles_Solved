#!/usr/bin/env python3
"""
Advent of Code 2019 - Day 12
The N-Body Problem
Solución completa: Parte 1 y Parte 2
"""

import math
from copy import deepcopy


def parse_input(lines):
    moons = []
    for line in lines:
        line = line.strip("<>\n")
        parts = line.split(", ")
        x = int(parts[0][2:])
        y = int(parts[1][2:])
        z = int(parts[2][2:])
        moons.append([x, y, z, 0, 0, 0])  # pos + vel
    return moons


def step(moons):
    # gravedad
    for i in range(len(moons)):
        for j in range(i + 1, len(moons)):
            for a in range(3):
                if moons[i][a] < moons[j][a]:
                    moons[i][a + 3] += 1
                    moons[j][a + 3] -= 1
                elif moons[i][a] > moons[j][a]:
                    moons[i][a + 3] -= 1
                    moons[j][a + 3] += 1

    # movimiento
    for m in moons:
        for a in range(3):
            m[a] += m[a + 3]


def energy(moons):
    total = 0
    for m in moons:
        pot = sum(abs(m[a]) for a in range(3))
        kin = sum(abs(m[a + 3]) for a in range(3))
        total += pot * kin
    return total


def lcm(a, b):
    return abs(a * b) // math.gcd(a, b)


def axis_cycle(moons, axis):
    seen = set()
    step_count = 0

    state = tuple((m[axis], m[axis + 3]) for m in moons)
    while state not in seen:
        seen.add(state)

        # gravedad
        for i in range(len(moons)):
            for j in range(i + 1, len(moons)):
                if moons[i][axis] < moons[j][axis]:
                    moons[i][axis + 3] += 1
                    moons[j][axis + 3] -= 1
                elif moons[i][axis] > moons[j][axis]:
                    moons[i][axis + 3] -= 1
                    moons[j][axis + 3] += 1

        # movimiento
        for m in moons:
            m[axis] += m[axis + 3]

        step_count += 1
        state = tuple((m[axis], m[axis + 3]) for m in moons)

    return step_count


def main():
    with open("input.txt") as f:
        lines = f.readlines()

    moons = parse_input(lines)
    moons_copy = deepcopy(moons)

    # ---------- Parte 1 ----------
    for _ in range(1000):
        step(moons)

    print("AoC 2019 - Day 12")
    print("Parte 1:", energy(moons))

    # ---------- Parte 2 ----------
    cx = axis_cycle(deepcopy(moons_copy), 0)
    cy = axis_cycle(deepcopy(moons_copy), 1)
    cz = axis_cycle(deepcopy(moons_copy), 2)

    print("Parte 2:", lcm(lcm(cx, cy), cz))


if __name__ == "__main__":
    main()
