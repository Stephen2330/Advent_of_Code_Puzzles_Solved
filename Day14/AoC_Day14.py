#!/usr/bin/env python3
"""
Advent of Code 2019 - Day 14
Space Stoichiometry
"""

from collections import defaultdict
import math

def parse():
    reactions = {}
    with open("input.txt") as f:
        for line in f:
            left, right = line.strip().split(" => ")
            qty_out, out = right.split()
            inputs = []
            for part in left.split(", "):
                q, name = part.split()
                inputs.append((name, int(q)))
            reactions[out] = (int(qty_out), inputs)
    return reactions


def ore_for_fuel(reactions, fuel_amount):
    need = defaultdict(int)
    extra = defaultdict(int)
    need["FUEL"] = fuel_amount

    while True:
        chem = next((c for c in need if c != "ORE" and need[c] > 0), None)
        if chem is None:
            break

        qty_needed = need[chem]
        if extra[chem]:
            used = min(extra[chem], qty_needed)
            qty_needed -= used
            extra[chem] -= used

        if qty_needed == 0:
            need[chem] = 0
            continue

        out_qty, inputs = reactions[chem]
        batches = math.ceil(qty_needed / out_qty)
        extra[chem] += batches * out_qty - qty_needed

        for name, q in inputs:
            need[name] += q * batches

        need[chem] = 0

    return need["ORE"]


def main():
    reactions = parse()

    # Parte 1
    print("AoC 2019 - Day 14")
    print("Parte 1:", ore_for_fuel(reactions, 1))

    # Parte 2
    ORE_LIMIT = 1_000_000_000_000
    lo, hi = 1, 10_000_000
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if ore_for_fuel(reactions, mid) <= ORE_LIMIT:
            lo = mid
        else:
            hi = mid - 1

    print("Parte 2:", lo)


if __name__ == "__main__":
    main()
