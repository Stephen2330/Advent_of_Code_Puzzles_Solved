#!/usr/bin/env python3
# day19_fast.py

from pathlib import Path

grid = Path("input.txt").read_text().splitlines()
H = len(grid)
W = max(len(r) for r in grid)

# Convertimos solo UNA VEZ en un acceso rápido por índice
# sin expandir toda la matriz: usamos un wrapper que devuelve ' ' si falta
class Grid:
    __slots__ = ("rows",)
    def __init__(self, rows):
        self.rows = rows
    def get(self, y, x):
        if 0 <= y < len(self.rows):
            row = self.rows[y]
            if 0 <= x < len(row):
                return row[x]
        return " "

G = Grid(grid)

# Encontramos la entrada
x = grid[0].index('|')
y = 0
dx, dy = 0, 1   # vamos hacia abajo al inicio

letters = []
steps = 0

while True:
    ch = G.get(y, x)
    if ch == " ":
        break

    steps += 1

    if 'A' <= ch <= 'Z':  # más rápido que .isalpha()
        letters.append(ch)

    if ch == '+':
        # giramos: solo 2 posibles direcciones nuevas
        if dx == 0:  # venimos vertical; podemos ir izquierda/derecha
            if G.get(y, x - 1) != ' ':
                dx, dy = -1, 0
            elif G.get(y, x + 1) != ' ':
                dx, dy = 1, 0
            else:
                break
        else:  # venimos horizontal; podemos ir arriba/abajo
            if G.get(y - 1, x) != ' ':
                dx, dy = 0, -1
            elif G.get(y + 1, x) != ' ':
                dx, dy = 0, 1
            else:
                break

    x += dx
    y += dy

print("Parte 1:", ''.join(letters))
print("Parte 2:", steps)
