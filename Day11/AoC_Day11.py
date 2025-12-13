#!/usr/bin/env python3
from pathlib import Path

serial = int(Path("input.txt").read_text().strip())
size = 300

# Crear grid 1-indexado
grid = [[0]*(size+1) for _ in range(size+1)]
for x in range(1, size+1):
    for y in range(1, size+1):
        rack_id = x + 10
        power = rack_id * y
        power += serial
        power *= rack_id
        power = (power // 100) % 10
        grid[x][y] = power - 5

# Crear tabla de sumas acumuladas
sat = [[0]*(size+1) for _ in range(size+1)]
for x in range(1,size+1):
    for y in range(1,size+1):
        sat[x][y] = grid[x][y] + sat[x-1][y] + sat[x][y-1] - sat[x-1][y-1]

def square_sum(x, y, s):
    """Suma del cuadrado s x s con esquina superior izquierda en (x,y)"""
    x2, y2 = x+s-1, y+s-1
    return sat[x2][y2] - sat[x-1][y2] - sat[x2][y-1] + sat[x-1][y-1]

# Parte 1: cuadrados 3x3
max_sum = float('-inf')
res1 = (0,0)
s = 3
for x in range(1, size-s+2):
    for y in range(1, size-s+2):
        total = square_sum(x,y,s)
        if total > max_sum:
            max_sum = total
            res1 = (x,y)
print("Día 11 - Parte 1:", res1)

# Parte 2: cuadrados de cualquier tamaño
max_sum = float('-inf')
res2 = (0,0,0)
for s in range(1, size+1):
    for x in range(1, size-s+2):
        for y in range(1, size-s+2):
            total = square_sum(x,y,s)
            if total > max_sum:
                max_sum = total
                res2 = (x,y,s)
print("Día 11 - Parte 2:", res2)
