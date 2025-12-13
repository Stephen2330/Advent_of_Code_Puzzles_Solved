from itertools import permutations
from collections import deque

def encontrar_puntos_y_dimensiones(grid_lines):
    """Encuentra la posición de los números y las dimensiones de la cuadrícula."""
    points = {}
    height = len(grid_lines)
    width = len(grid_lines[0])
    
    for y in range(height):
        for x in range(width):
            char = grid_lines[y][x]
            if char.isdigit():
                points[int(char)] = (y, x)
                
    return points, width, height

def bfs_distancia(grid_lines, start_pos, end_pos, width, height):
    """BFS para encontrar la distancia más corta entre dos puntos."""
    queue = deque([(start_pos, 0)])
    visited = {start_pos}
    
    while queue:
        (y, x), dist = queue.popleft()
        
        if (y, x) == end_pos:
            return dist
            
        for dy, dx in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
            ny, nx = y + dy, x + dx
            
            if (0 <= ny < height and 0 <= nx < width and
                grid_lines[ny][nx] != '#' and (ny, nx) not in visited):
                
                visited.add((ny, nx))
                queue.append(((ny, nx), dist + 1))
                
    return float('inf')

def resolver_dia24(input_data):
    """
    Resuelve el problema de Air Duct Spelunking usando BFS + Permutaciones.
    """
    grid_lines = input_data.strip().split('\n')
    points, width, height = encontrar_puntos_y_dimensiones(grid_lines)
    num_points = len(points)
    
    # 1. Fase 1: Pre-calcular la matriz de distancias (distancias[i][j])
    distances = {} 
    
    # Solo necesitamos calcular la distancia una vez (i -> j es igual a j -> i)
    for i in range(num_points):
        for j in range(i + 1, num_points):
            start = points[i]
            end = points[j]
            dist = bfs_distancia(grid_lines, start, end, width, height)
            
            distances[(i, j)] = dist
            distances[(j, i)] = dist
            
    # 2. Fase 2: Buscar el camino más corto
    
    # Los puntos a visitar (todos excepto 0)
    intermediate_points = [i for i in range(1, num_points)]
    
    min_dist_p1 = float('inf')
    min_dist_p2 = float('inf')
    
    # Iterar sobre todas las permutaciones de los puntos intermedios
    for perm in permutations(intermediate_points):
        
        # Ruta completa: 0 -> p1 -> p2 -> ... -> pN
        current_path = [0] + list(perm)
        current_dist = 0
        
        # Calcular la distancia de esta ruta
        for i in range(len(current_path) - 1):
            start = current_path[i]
            end = current_path[i+1]
            current_dist += distances[(start, end)]
        
        # Parte 1: 0 -> ... -> pN
        min_dist_p1 = min(min_dist_p1, current_dist)
        
        # Parte 2: 0 -> ... -> pN -> 0 (Regreso)
        dist_p2 = current_dist + distances[(current_path[-1], 0)]
        min_dist_p2 = min(min_dist_p2, dist_p2)

    return min_dist_p1, min_dist_p2

# --- Ejecución ---
try:
    with open('input.txt', 'r') as f:
        INPUT_DATA_24 = f.read() 
except FileNotFoundError:
    print("¡Advertencia! 'input.txt' no encontrado para el Día 24. Usando ejemplo.")
    INPUT_DATA_24 = """
###########
#0.1.....2#
#.#######.#
#4.......3#
###########
"""

dist_p1, dist_p2 = resolver_dia24(INPUT_DATA_24)

print(f"\n--- Día 24, Resultados ---")
print(f"Parte 1 (Camino más corto): {dist_p1}")
print(f"Parte 2 (Camino más corto con regreso a 0): {dist_p2}")