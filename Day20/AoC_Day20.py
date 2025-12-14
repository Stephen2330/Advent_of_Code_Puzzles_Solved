# AoC 2020 - Day 20: Jurassic Jigsaw
# Versión final con backtracking para Parte 2

from itertools import product
import math

# ----------------------------
# Leer y parsear input
# ----------------------------
with open("input.txt") as f:
    data = [block.strip() for block in f.read().split("\n\n") if block.strip()]

tiles = {}
for block in data:
    lines = block.splitlines()
    tile_id = int(lines[0][5:-1])
    tiles[tile_id] = lines[1:]

tile_size = len(next(iter(tiles.values())))  # tamaño de tile (incluyendo bordes)

# ----------------------------
# Funciones auxiliares
# ----------------------------
def rotate(tile):
    """Rota un tile 90° clockwise."""
    return [''.join(row[i] for row in reversed(tile)) for i in range(len(tile))]

def flips_and_rotations(tile):
    """Devuelve todas las 8 variantes (4 rotaciones x 2 flips)."""
    for flip in [False, True]:
        t = tile[::-1] if flip else tile
        for _ in range(4):
            yield t
            t = rotate(t)

def edges(tile):
    """Devuelve los bordes top, bottom, left, right."""
    top = tile[0]
    bottom = tile[-1]
    left = ''.join(r[0] for r in tile)
    right = ''.join(r[-1] for r in tile)
    return top, bottom, left, right

# ----------------------------
# Parte 1: encontrar esquinas
# ----------------------------
all_edges = {}
for tid, tile in tiles.items():
    all_edges[tid] = set()
    for var in flips_and_rotations(tile):
        all_edges[tid].update(edges(var))
        all_edges[tid].update(e[::-1] for e in edges(var))

corner_ids = []
for tid, es in all_edges.items():
    count = 0
    for t2, e2 in all_edges.items():
        if tid == t2:
            continue
        if es & e2:  # si hay borde compartido
            count += 1
    if count == 2:
        corner_ids.append(tid)

from functools import reduce
import operator
print("Day 20 - Parte 1:", reduce(operator.mul, corner_ids))

# ----------------------------
# Parte 2 optimizada: ensamblaje rápido
# ----------------------------

# Clasificar tiles: esquinas, bordes, interiores
N = int(math.sqrt(len(tiles)))
all_tile_ids = set(tiles.keys())
corner_set = set(corner_ids)
edge_set = all_tile_ids - corner_set
interior_set = edge_set.copy()  # luego filtramos bordes que son solo interior

# Vecinos por borde para identificar bordes
neighbor_count = {tid: 0 for tid in tiles}
for tid, es in all_edges.items():
    for t2, e2 in all_edges.items():
        if tid==t2: continue
        if es & e2: neighbor_count[tid] += 1

# Bordes = tiles con 3 vecinos, interiores = tiles con 4 vecinos
border_set = {tid for tid,count in neighbor_count.items() if count==3}
interior_set = {tid for tid,count in neighbor_count.items() if count==4}

# Preparar grid vacío
grid = [[None]*N for _ in range(N)]
used = set()

def fits_optimized(r, c, tid, var):
    top, bottom, left, right = edges(var)
    # vecino arriba
    if r>0 and grid[r-1][c]:
        _, above_tile = grid[r-1][c]
        _, above_bottom, _, _ = edges(above_tile)
        if above_bottom != top: return False
    # vecino izquierda
    if c>0 and grid[r][c-1]:
        _, left_tile = grid[r][c-1]
        _, _, _, left_right = edges(left_tile)
        if left_right != left: return False
    return True

def assemble_optimized(r=0, c=0):
    if r == N: return True
    next_r, next_c = (r, c+1) if c+1 < N else (r+1, 0)
    # seleccionar candidatos según posición
    if (r in [0,N-1]) and (c in [0,N-1]):
        candidates = corner_set - used
    elif r==0 or r==N-1 or c==0 or c==N-1:
        candidates = border_set - used
    else:
        candidates = interior_set - used
    for tid in candidates:
        for var in flips_and_rotations(tiles[tid]):
            if fits_optimized(r,c,tid,var):
                grid[r][c] = (tid,var)
                used.add(tid)
                if assemble_optimized(next_r,next_c):
                    return True
                used.remove(tid)
                grid[r][c] = None
    return False

assemble_optimized()



# ----------------------------
# Construir imagen final sin bordes
# ----------------------------
image = []
for r in range(N):
    rows = ['']*(tile_size-2)
    for c in range(N):
        _, tile_var = grid[r][c]
        inner = [row[1:-1] for row in tile_var[1:-1]]
        for i in range(tile_size-2):
            rows[i] += inner[i]
    image.extend(rows)

# ----------------------------
# Buscar monstruos de mar
# ----------------------------
monster = [
    "                  # ",
    "#    ##    ##    ###",
    " #  #  #  #  #  #   "
]
monster_coords = [(r,c) for r,row in enumerate(monster) for c,ch in enumerate(row) if ch=='#']

def count_monsters(img):
    H = len(img)
    W = len(img[0])
    count = 0
    for i in range(H - len(monster) + 1):
        for j in range(W - len(monster[0]) + 1):
            if all(img[i+r][j+c]=='#' for r,c in monster_coords):
                count += 1
    return count

# Probar todas las rotaciones y flips de la imagen final
found = False
for img_var in flips_and_rotations(image):
    img_list = [list(row) for row in img_var]
    n = count_monsters(img_list)
    if n:
        roughness = sum(row.count('#') for row in img_list) - n*len(monster_coords)
        print("Day 20 - Parte 2:", roughness)
        found = True
        break

if not found:
    print("Day 20 - Parte 2: no se encontraron monstruos")
