#!/usr/bin/env python3
"""
AoC 2017 - Day 3: Spiral Memory
Solución completa en Python (Parte 1 y Parte 2)
Lee input.txt con un único número.
"""

from pathlib import Path
import math
from collections import defaultdict

# Leer número n
n = int(Path("input.txt").read_text().strip())


# -------------------------
# PARTE 1 (corregida)
# -------------------------

def part1(n):
    if n == 1:
        return 0

    # Determinar anillo
    ring = math.ceil((math.sqrt(n) - 1) / 2)

    # Valor máximo del anillo
    max_val = (2 * ring + 1)**2

    # Centros de los 4 lados
    centers = [
        max_val - ring,
        max_val - 3 * ring,
        max_val - 5 * ring,
        max_val - 7 * ring,
    ]

    min_dist = min(abs(n - c) for c in centers)

    return ring + min_dist



# -------------------------
# PARTE 2
# -------------------------

def part2(n):
    # Movimientos en orden espiral: derecha, arriba, izquierda, abajo
    dirs = [(1,0), (0,1), (-1,0), (0,-1)]

    g = defaultdict(int)
    g[(0,0)] = 1  # centro

    x = y = 0
    step = 1      # cantidad de pasos por dirección
    d = 0         # dirección actual

    def neigh(x, y):
        return sum(
            g[(x + dx, y + dy)]
            for dx in (-1, 0, 1)
            for dy in (-1, 0, 1)
            if dx or dy
        )

    val = 1
    while val <= n:
        for _ in range(2):  # cada "step" se repite dos veces
            for _ in range(step):
                # mover
                x += dirs[d][0]
                y += dirs[d][1]

                # calcular valor nuevo
                val = neigh(x, y)
                g[(x, y)] = val

                if val > n:
                    return val

            d = (d + 1) % 4  # siguiente dirección

        step += 1  # aumentar tamaño del espiral

    return None



# -------------------------
# Ejecutar
# -------------------------

print("Parte 1:", part1(n))
print("Parte 2:", part2(n))
