# AoC 2020 - Day 3: Toboggan Trajectory

# ------------------------------------------------
# Lee el mapa desde 'input.txt'
# ------------------------------------------------
with open("input.txt", "r") as f:
    grid = [line.strip() for line in f.readlines()]

def count_trees(right, down):
    x, y = 0, 0
    trees = 0
    width = len(grid[0])
    
    while y < len(grid):
        if grid[y][x % width] == '#':
            trees += 1
        x += right
        y += down
    return trees

# ------------------------------------------------
# Parte 1: pendiente derecha 3, abajo 1
# ------------------------------------------------
part1 = count_trees(3, 1)
print("Parte 1:")
print(f"Árboles encontrados: {part1}")

# ------------------------------------------------
# Parte 2: varias pendientes
# ------------------------------------------------
slopes = [(1,1), (3,1), (5,1), (7,1), (1,2)]
product = 1
for r, d in slopes:
    product *= count_trees(r, d)

print("\nParte 2:")
print(f"Producto de árboles: {product}")
