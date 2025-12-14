#!/usr/bin/env python3
"""
Advent of Code 2019 - Day 20
Donut Maze
Solución completa corregida: Parte 1 y Parte 2
"""

from collections import deque, defaultdict

# ---------------- Map parsing (Corregido) ----------------

def parse_maze(filename):
    grid = {}
    with open(filename) as f:
        lines = [line.rstrip('\n') for line in f]
    height = len(lines)
    width = max(len(line) for line in lines)

    for y, line in enumerate(lines):
        for x, c in enumerate(line.ljust(width)):
            grid[(x, y)] = c

    portals = defaultdict(list)
    portal_points = {}
    
    # 1. Iterar sobre todos los puntos del mapa
    for (x, y), c in grid.items():
        if c.isupper():
            # 2. Buscar si hay una segunda letra adyacente (portal vertical u horizontal)
            for dx, dy in [(0,1), (1,0)]:
                nx, ny = x+dx, y+dy
                c2 = grid.get((nx, ny), ' ')
                
                if c2.isupper():
                    # Portal encontrado: C + C2
                    
                    # 3. Encontrar el punto de acceso '.' adyacente a ambas letras
                    # Los vecinos de (x, y) y (nx, ny)
                    points_to_check = [
                        (x-dx, y-dy), # Antes de (x,y)
                        (x+2*dx, y+2*dy) if dx > 0 else (x+dx, y+dy+1), # Despues de (nx,ny)
                        (x-dy, y-dx), # Lateral 1
                        (x+dy, y+dx)  # Lateral 2
                    ]
                    
                    # Identificar la posición del '.'
                    px, py = None, None
                    for check_x, check_y in [ (x-dx, y-dy), (nx+dx, ny+dy) ]:
                        if grid.get((check_x, check_y), '#') == '.':
                            px, py = check_x, check_y
                            break
                    
                    # Si la orientación es vertical, las letras son C encima de C2
                    if dy > 0 and dx == 0: # Vertical (ej: A encima de A)
                        name = c + c2
                        # Si el punto de acceso es encima de C, el nombre es C+C2
                        # Si el punto de acceso es debajo de C2, el nombre es C+C2
                    
                    # Si la orientación es horizontal, las letras son C a la izquierda de C2
                    elif dx > 0 and dy == 0: # Horizontal (ej: A a la izquierda de A)
                        name = c + c2
                        
                    # Asegurar orden lexicográfico para el nombre (ej: "BA" -> "AB")
                    name = min(c, c2) + max(c, c2) if c != c2 else c + c2

                    if px is not None:
                        portal_points[(px, py)] = name
                        portals[name].append((px, py))


    start = portals['AA'][0]
    end = portals['ZZ'][0]
    
    # Determinar portales interiores/externos
    # Se usa el rango del andamio '.' para determinar el borde interior
    max_x = max(x for x,y in grid if grid.get((x,y)) == '.')
    min_x = min(x for x,y in grid if grid.get((x,y)) == '.')
    max_y = max(y for x,y in grid if grid.get((x,y)) == '.')
    min_y = min(y for x,y in grid if grid.get((x,y)) == '.')

    # El borde interior del "donut" está en el medio del laberinto.
    # Usamos un margen de 2 (letras + un espacio)
    inner_boundary_x = min_x + 3
    inner_boundary_y = min_y + 3
    outer_boundary_x = max_x - 3
    outer_boundary_y = max_y - 3
    
    portal_type = {}
    for pos in portal_points.keys():
        x, y = pos
        # Los portales exteriores están cerca de los bordes absolutos
        if x <= inner_boundary_x or x >= outer_boundary_x or \
           y <= inner_boundary_y or y >= outer_boundary_y:
            portal_type[pos] = True  # True = exterior
        else:
            portal_type[pos] = False # False = interior

    return grid, portal_points, portals, portal_type, start, end

# ---------------- BFS (Corregido) ----------------

def bfs_maze(grid, portal_points, portals, portal_type, start, end, recursive=False):
    # En la Parte 2, el estado es (posición, nivel)
    # En la Parte 1 (no recursiva), level siempre es 0
    queue = deque([(start, 0, 0)])  # position, steps, level
    seen = set([(start, 0)])
    
    while queue:
        pos, steps, level = queue.popleft()
        
        # 1. Condición de Salida
        if pos == end:
            if not recursive:
                return steps # Parte 1: Simplemente llegar al final
            if recursive and level == 0:
                return steps # Parte 2: Llegar al final EN EL NIVEL 0
            # Si Parte 2 y level > 0, ignoramos y seguimos buscando

        # 2. Movimientos Normales (vecinos)
        for dx, dy in [(0,1), (0,-1), (1,0), (-1,0)]:
            npos = (pos[0]+dx, pos[1]+dy)
            
            # Solo si es un camino ('.') y el estado (posición, nivel) no ha sido visitado
            if grid.get(npos, '#') == '.' and (npos, level) not in seen:
                seen.add((npos, level))
                queue.append((npos, steps+1, level))

        # 3. Uso de Portal
        if pos in portal_points:
            name = portal_points[pos]
            
            # 'AA' y 'ZZ' no son portales de teletransporte (solo inicio/fin)
            if name in ('AA', 'ZZ'): 
                continue 

            # Encontrar el otro extremo del portal
            other_portal_pos = [p for p in portals[name] if p != pos][0]
            
            new_level = level
            
            if recursive:
                is_exterior = portal_type[pos]
                
                if is_exterior:
                    # Portal exterior: baja un nivel
                    new_level -= 1
                    if new_level < 0: continue # No se puede ir por debajo del nivel 0
                else:
                    # Portal interior: sube un nivel
                    new_level += 1
            
            # Si el nuevo estado es válido y no ha sido visitado
            if new_level >= 0 and (other_portal_pos, new_level) not in seen:
                seen.add((other_portal_pos, new_level))
                # El teletransporte cuesta 1 paso
                queue.append((other_portal_pos, steps + 1, new_level)) 
    
    return -1

# ---------------- Main ----------------

def main():
    try:
        grid, portal_points, portals, portal_type, start, end = parse_maze("input.txt")
    except Exception as e:
        print(f"Error al parsear el laberinto: {e}")
        return

    # Parte 1: Laberinto plano (recursive=False)
    steps1 = bfs_maze(grid, portal_points, portals, portal_type, start, end, recursive=False)
    
    # Parte 2: Laberinto recursivo (recursive=True)
    steps2 = bfs_maze(grid, portal_points, portals, portal_type, start, end, recursive=True)

    print("AoC 2019 - Day 20")
    print("Parte 1 (Mínimos pasos):", steps1)
    print("Parte 2 (Mínimos pasos en laberinto recursivo):", steps2)

if __name__ == "__main__":
    main()