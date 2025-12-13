#!/usr/bin/env python3
"""
AoC 2016 - Day 1: No Time for a Taxicab
Lee instrucciones desde 'input.txt' (mismo directorio), resuelve Parte 1 y Parte 2.

Formato esperado del input (una línea o varias, separadas por comas/espacios):
R2, L3, R2, R4, L2, L1, ...
"""
from pathlib import Path

INPUT_FILE = "input.txt"

def parse_instructions(text):
    # Normaliza: separa por comas o espacios, quita espacios en blanco
    parts = []
    for token in text.replace("\n", " ").split(","):
        token = token.strip()
        if not token:
            continue
        # token puede contener espacios si el input usó espacios en vez de comas
        for sub in token.split():
            s = sub.strip()
            if s:
                parts.append(s)
    # Si input fue "R2 L3 R4" sin comas, el método anterior puede producir un solo elemento "R2 L3 R4"
    # Por eso hacemos una pasada extra:
    flat = []
    for p in parts:
        if "," in p:
            for q in p.split(","):
                q = q.strip()
                if q:
                    flat.append(q)
        elif " " in p:
            for q in p.split():
                q = q.strip()
                if q:
                    flat.append(q)
        else:
            flat.append(p)
    # Finalmente, filtrar y estandarizar (ej: "R2" -> ("R", 2))
    instr = []
    for p in flat:
        p = p.strip()
        if not p:
            continue
        turn = p[0].upper()
        num = p[1:]
        if turn not in ("R", "L"):
            # en caso de formato raro, intentar extraer el primer char como turno
            turn = p[0]
        try:
            steps = int(num)
        except ValueError:
            # si vienen separados por espacio: "R 2"
            parts2 = p.split()
            if len(parts2) == 2 and parts2[0].upper() in ("R","L"):
                turn = parts2[0].upper()
                try:
                    steps = int(parts2[1])
                except ValueError:
                    raise ValueError(f"No pude parsear la instrucción: '{p}'")
            else:
                raise ValueError(f"No pude parsear la instrucción: '{p}'")
        instr.append((turn, steps))
    return instr

def move_and_solve(instructions):
    # Orientación: 0=N, 1=E, 2=S, 3=W
    dir_idx = 0
    x = y = 0

    # Para parte 2
    visited = set()
    visited.add((0,0))
    first_revisit = None

    # vectores para N,E,S,W
    deltas = {
        0: (0, 1),   # N: y+
        1: (1, 0),   # E: x+
        2: (0, -1),  # S: y-
        3: (-1, 0),  # W: x-
    }

    for turn, steps in instructions:
        if turn == "R":
            dir_idx = (dir_idx + 1) % 4
        elif turn == "L":
            dir_idx = (dir_idx - 1) % 4
        else:
            raise ValueError(f"Instrucción desconocida: '{turn}'")

        dx, dy = deltas[dir_idx]

        # Avanzar paso a paso (necesario para detectar revisitas)
        for _ in range(steps):
            x += dx
            y += dy
            if first_revisit is None:
                if (x,y) in visited:
                    first_revisit = (x,y)
                else:
                    visited.add((x,y))

    part1 = abs(x) + abs(y)
    part2 = abs(first_revisit[0]) + abs(first_revisit[1]) if first_revisit is not None else None
    return part1, part2, first_revisit

def main():
    p = Path(INPUT_FILE)
    if not p.exists():
        print(f"Error: no encontré '{INPUT_FILE}' en el directorio actual.")
        return

    text = p.read_text(encoding="utf-8").strip()
    if not text:
        print(f"'{INPUT_FILE}' está vacío.")
        return

    try:
        instr = parse_instructions(text)
    except ValueError as e:
        print("Error al parsear instrucciones:", e)
        return

    part1, part2, first_revisit = move_and_solve(instr)

    print("AoC 2016 — Day 1: No Time for a Taxicab")
    print("--------------------------------------")
    print(f"Paso total final: (distancia Manhattan) = {part1}")
    if part2 is not None:
        print(f"Primera posición duplicada: {first_revisit} -> distancia = {part2}")
    else:
        print("No se encontró ninguna posición visitada dos veces durante el recorrido.")

if __name__ == "__main__":
    main()
