#!/usr/bin/env python3
"""
Advent of Code 2019 - Day 10
Monitoring Station
Solución completa: Parte 1 y Parte 2
"""

import math
from collections import defaultdict

INPUT_FILE = "input.txt"


def gcd(a, b):
    while b:
        a, b = b, a % b
    return abs(a)


def parse_asteroids(grid):
    asteroids = []
    for y, row in enumerate(grid):
        for x, c in enumerate(row):
            if c == "#":
                asteroids.append((x, y))
    return asteroids


def visible_from(a, asteroids):
    ax, ay = a
    seen = set()
    for bx, by in asteroids:
        if (ax, ay) == (bx, by):
            continue
        dx = bx - ax
        dy = by - ay
        g = gcd(dx, dy)
        seen.add((dx // g, dy // g))
    return len(seen)


def best_station(asteroids):
    best = None
    best_count = 0
    for a in asteroids:
        c = visible_from(a, asteroids)
        if c > best_count:
            best_count = c
            best = a
    return best, best_count


def vaporization_order(station, asteroids):
    sx, sy = station
    targets = defaultdict(list)

    for x, y in asteroids:
        if (x, y) == station:
            continue
        dx = x - sx
        dy = y - sy
        angle = math.atan2(dx, -dy)
        if angle < 0:
            angle += 2 * math.pi
        dist = dx * dx + dy * dy
        targets[angle].append((dist, x, y))

    for angle in targets:
        targets[angle].sort()

    angles = sorted(targets.keys())
    vaporized = []

    while targets:
        for angle in angles:
            if angle in targets and targets[angle]:
                _, x, y = targets[angle].pop(0)
                vaporized.append((x, y))
                if not targets[angle]:
                    del targets[angle]
        angles = sorted(targets.keys())

    return vaporized


def main():
    with open(INPUT_FILE) as f:
        grid = [line.strip() for line in f]

    asteroids = parse_asteroids(grid)

    # ---------- Parte 1 ----------
    station, count = best_station(asteroids)
    print("AoC 2019 - Day 10")
    print("Parte 1:", count)

    # ---------- Parte 2 ----------
    order = vaporization_order(station, asteroids)
    x200, y200 = order[199]
    print("Parte 2:", x200 * 100 + y200)


if __name__ == "__main__":
    main()
