def count_on_neighbors(grid, x, y):
    """Cuenta vecinos encendidos (#) alrededor de (x, y)."""
    n = 0
    for dx in (-1, 0, 1):
        for dy in (-1, 0, 1):
            if dx == 0 and dy == 0:
                continue
            nx, ny = x + dx, y + dy
            if 0 <= nx < len(grid) and 0 <= ny < len(grid[0]):
                if grid[nx][ny] == "#":
                    n += 1
    return n

def step(grid):
    """Simula un paso según las reglas normales (Parte 1)."""
    n = len(grid)
    m = len(grid[0])
    new = [row[:] for row in grid]

    for i in range(n):
        for j in range(m):
            neighbors = count_on_neighbors(grid, i, j)
            if grid[i][j] == "#":
                new[i][j] = "#" if neighbors in (2, 3) else "."
            else:
                new[i][j] = "#" if neighbors == 3 else "."
    return new

def step_stuck(grid):
    """Simula un paso manteniendo las esquinas encendidas (Parte 2)."""
    n = len(grid)
    m = len(grid[0])
    new = [row[:] for row in grid]

    for i in range(n):
        for j in range(m):
            if (i, j) in [(0,0), (0,m-1), (n-1,0), (n-1,m-1)]:
                new[i][j] = "#"
                continue

            neighbors = count_on_neighbors(grid, i, j)
            if grid[i][j] == "#":
                new[i][j] = "#" if neighbors in (2, 3) else "."
            else:
                new[i][j] = "#" if neighbors == 3 else "."
    return new

# ----------------------------------------------------------
# LECTURA
# ----------------------------------------------------------
with open("input.txt") as f:
    original = [list(line.strip()) for line in f]

# -------------------------
# PARTE 1
# -------------------------
grid = [row[:] for row in original]

for _ in range(100):
    grid = step(grid)

part1 = sum(row.count("#") for row in grid)
print("Parte 1 – Luces encendidas:", part1)

# -------------------------
# PARTE 2
# -------------------------
grid = [row[:] for row in original]

# Fuerza las cuatro esquinas a '#'
n = len(grid)
m = len(grid[0])
for (x, y) in [(0,0), (0,m-1), (n-1,0), (n-1,m-1)]:
    grid[x][y] = "#"

for _ in range(100):
    grid = step_stuck(grid)

part2 = sum(row.count("#") for row in grid)
print("Parte 2 – Luces encendidas (esquinas forzadas):", part2)
