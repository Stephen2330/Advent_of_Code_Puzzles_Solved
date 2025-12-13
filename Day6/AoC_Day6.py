#!/usr/bin/env python3
"""
AoC 2016 - Day 6: Signals and Noise
Lee 'input.txt' y reconstruye el mensaje:
- Parte 1: letra más frecuente por columna
- Parte 2: letra menos frecuente por columna
"""

from pathlib import Path
from collections import Counter

INPUT_FILE = "input.txt"

def main():
    path = Path(INPUT_FILE)
    if not path.exists():
        print(f"No se encontró {INPUT_FILE}")
        return

    lines = [line.strip() for line in path.read_text().splitlines() if line.strip()]
    if not lines:
        print("El input está vacío.")
        return

    # Todas las líneas tienen el mismo largo (según el enunciado)
    width = len(lines[0])
    columns = [[] for _ in range(width)]

    # Construir columnas
    for line in lines:
        for i, ch in enumerate(line):
            columns[i].append(ch)

    # Parte 1: letra más frecuente por columna
    part1 = "".join(Counter(col).most_common(1)[0][0] for col in columns)

    # Parte 2: letra menos frecuente por columna
    part2 = "".join(sorted(Counter(col).items(), key=lambda x: (x[1], x[0]))[0][0] for col in columns)

    print("AoC 2016 — Day 6: Signals and Noise")
    print("----------------------------------")
    print("Parte 1 (más frecuentes):", part1)
    print("Parte 2 (menos frecuentes):", part2)

if __name__ == "__main__":
    main()
