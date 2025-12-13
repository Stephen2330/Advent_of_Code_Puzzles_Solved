#!/usr/bin/env python3
"""
AoC 2016 - Day 11: Radioisotope Thermoelectric Generators
Parser corregido y leves optimizaciones para BFS.
"""

from collections import deque
from pathlib import Path
import re

INPUT_FILE = "input.txt"

def canonicalize(elevator, items):
    # items: lista de pares (g_floor, c_floor)
    return (elevator, tuple(sorted(items)))

def is_valid(items):
    gens = {g for g, _ in items}
    for g, c in items:
        if g != c and c in gens:
            return False
    return True

def neighbors(state):
    elevator, items = state
    floors = [set() for _ in range(4)]
    for idx, (g, c) in enumerate(items):
        floors[g].add(("G", idx))
        floors[c].add(("C", idx))

    current = floors[elevator]
    movable = list(current)

    # Poda: si no hay nada por debajo, no necesitamos considerar movimientos hacia abajo
    anything_below = any(len(floors[f]) > 0 for f in range(0, elevator))

    combos = []
    L = len(movable)
    for i in range(L):
        combos.append([movable[i]])
        for j in range(i+1, L):
            combos.append([movable[i], movable[j]])

    for group in combos:
        for dest in (elevator + 1, elevator - 1):
            if not (0 <= dest < 4):
                continue
            # poda: si intentamos bajar pero no hay nada abajo, saltar
            if dest < elevator and not anything_below:
                continue

            new_items = [list(x) for x in items]
            for typ, idx in group:
                if typ == "G":
                    new_items[idx][0] = dest
                else:
                    new_items[idx][1] = dest

            new_items_tuples = [tuple(x) for x in new_items]
            if is_valid(new_items_tuples):
                yield canonicalize(dest, new_items_tuples)

def steps_to_goal(initial):
    goal_items = tuple(sorted([(3,3)] * len(initial[1])))
    goal = (3, goal_items)

    q = deque()
    q.append((initial, 0))
    seen = {initial}

    while q:
        state, d = q.popleft()
        if state == goal:
            return d
        for nx in neighbors(state):
            if nx not in seen:
                seen.add(nx)
                q.append((nx, d + 1))
    return None

def parse_input(text):
    """
    Parsea el input del puzzle Day 11.
    Captura tanto 'X generator' como 'X-compatible generator' y 'X-compatible microchip'.
    Devuelve lista de (g_floor, c_floor) ordenada por nombre.
    """
    entity = {}  # nombre -> [g_floor, c_floor]

    for floor, line in enumerate(text.splitlines()):
        line = line.lower()

        # Generadores: aceptar "promethium generator" y "promethium-compatible generator"
        for match in re.findall(r"(\w+)(?:-compatible)? generator", line):
            name = match
            ent = entity.setdefault(name, [None, None])
            ent[0] = floor

        # Microchips: normalmente "x-compatible microchip"
        for match in re.findall(r"(\w+)-compatible microchip", line):
            name = match
            ent = entity.setdefault(name, [None, None])
            ent[1] = floor

    items = []
    for name, (g, c) in sorted(entity.items()):
        # No debería pasar que falte alguno; si ocurre, fallback a piso 0
        if g is None:
            g = 0
        if c is None:
            c = 0
        items.append((g, c))

    return items

def main():
    text = Path(INPUT_FILE).read_text().strip()
    if not text:
        print(f"No encontré input en '{INPUT_FILE}' o está vacío.")
        return

    items = parse_input(text)
    # Muestro lo que se detectó para que puedas verificar
    print("Items detectados (generator_floor, chip_floor) por elemento:")
    for it in items:
        print(it)
    print("Número de pares:", len(items))

    initial = canonicalize(0, items)

    # Parte 1
    p1 = steps_to_goal(initial)
    print("Parte 1:", p1)

    # Parte 2: agrega dos pares extra en piso 0 (elerium y dilithium)
    items2 = list(items) + [(0,0), (0,0)]
    initial2 = canonicalize(0, items2)
    p2 = steps_to_goal(initial2)
    print("Parte 2:", p2)

if __name__ == "__main__":
    main()
