import re
from collections import deque

def parsear_input_dia22(input_data):
    """
    Parsea el input y retorna un diccionario de nodos.
    Key: (x, y) tuple. Value: {'size': S, 'used': U, 'avail': A}
    """
    nodes = {}
    # Patrón: /dev/grid/node-x0-y0     90T   80T    10T   88%
    pattern = re.compile(r'/dev/grid/node-x(\d+)-y(\d+)\s+(\d+)T\s+(\d+)T\s+(\d+)T\s+\d+%')
    
    for line in input_data.strip().split('\n'):
        match = pattern.search(line)
        if match:
            x, y, size, used, avail = map(int, match.groups())
            nodes[(x, y)] = {'size': size, 'used': used, 'avail': avail}
            
    return nodes

def resolver_dia22_parte1(nodes):
    """Cuenta los pares viables (A, B)."""
    viable_pairs = 0
    node_list = list(nodes.keys())
    
    for i in range(len(node_list)):
        for j in range(len(node_list)):
            pos_a = node_list[i]
            pos_b = node_list[j]
            
            if pos_a == pos_b:
                continue
                
            node_a = nodes[pos_a]
            node_b = nodes[pos_b]
            
            # Condición 1: Used(A) > 0
            # Condición 2: Used(A) <= Avail(B)
            if node_a['used'] > 0 and node_a['used'] <= node_b['avail']:
                viable_pairs += 1
                
    return viable_pairs

# ... (parsear_input_dia22 y resolver_dia22_parte1 se mantienen igual)

def resolver_dia22_parte2(nodes):
    """
    Encuentra los pasos para mover el dato objetivo de (MaxX, 0) a (0, 0).
    Se usa BFS para mover el nodo vacío alrededor de los obstáculos.
    """
    
    # Determinar el tamaño de la cuadrícula
    max_x = max(x for x, y in nodes.keys())
    max_y = max(y for x, y in nodes.keys())
    
    # 1. Identificar el nodo "Agujero" (Empty) y los "Obstáculos" (Large)
    empty_node_pos = None
    obstacle_positions = set()
    
    # Determinamos el umbral para el nodo Obstáculo. El umbral usado (400) es razonable,
    # ya que los nodos "Small" suelen tener capacidad < 100 y "Large" > 400.
    large_size_threshold = 400 
    
    for pos, data in nodes.items():
        if data['used'] == 0:
            empty_node_pos = pos
        # El obstáculo es cualquier nodo cuyo tamaño de datos usados (Used) es mayor
        # que la capacidad disponible (Avail) del nodo vacío. 
        # Si Used > Avail_del_Empty_Node, no se puede mover.
        # Ya que todos los nodos "small" tienen ~90T de Size, y los "large" ~500T de Used,
        # el umbral de 400T de Used es una buena heurística para los obstáculos fijos.
        if data['used'] > large_size_threshold: 
            obstacle_positions.add(pos)
            
    if empty_node_pos is None:
        raise Exception("No se encontró el nodo vacío inicial.")

    # --- Fase 1: Mover el Empty Node al lado del Goal Data ---
    
    # El Empty Node necesita llegar a la posición (MaxX - 1, 0)
    target_empty_pos = (max_x - 1, 0)
    
    # BFS para encontrar el camino más corto del nodo vacío
    queue = deque([(empty_node_pos, 0)])
    visited = {empty_node_pos}
    steps_to_goal_neighbor = -1
    
    while queue:
        (ex, ey), steps = queue.popleft()
        
        if (ex, ey) == target_empty_pos:
            steps_to_goal_neighbor = steps
            break
            
        for dx, dy in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
            next_ex, next_ey = ex + dx, ey + dy
            next_empty_pos = (next_ex, next_ey)
            
            if (0 <= next_ex <= max_x and 0 <= next_ey <= max_y and 
                next_empty_pos not in visited and 
                next_empty_pos not in obstacle_positions):
                
                visited.add(next_empty_pos)
                queue.append((next_empty_pos, steps + 1))

    if steps_to_goal_neighbor == -1:
        raise Exception("No se puede mover el nodo vacío alrededor de los obstáculos.")

    # --- Fase 2: Mover el dato objetivo a (0, 0) ---
    
    # El dato debe moverse MaxX veces a la izquierda (de MaxX a 0).
    # 1. Pasos para llevar E a (MaxX-1, 0): steps_to_goal_neighbor
    # 2. Primer movimiento de D a (MaxX-1, 0): 1 paso (E termina en (MaxX, 0))
    # 3. Los MaxX - 1 movimientos restantes (Danza de 5 pasos)
    
    # Fórmula: Pasos_Fase_1 + 1 + (MaxX - 1) * 5
    total_movement_steps = steps_to_goal_neighbor + 1 + (max_x - 1) * 5
    
    return total_movement_steps

# --- Ejecución (Mantenido igual) ---
# ... (El bloque de ejecución es el mismo)

# --- Ejecución ---
try:
    with open('input.txt', 'r') as f:
        INPUT_DATA_22 = f.read() 
except FileNotFoundError:
    print("¡Advertencia! 'input.txt' no encontrado para el Día 22.")
    INPUT_DATA_22 = """
Filesystem            Size  Used  Avail  Use%
/dev/grid/node-x0-y0   10T    8T     2T   80%
/dev/grid/node-x0-y1   10T    9T     1T   90%
/dev/grid/node-x0-y2   10T    6T     4T   60%
/dev/grid/node-x1-y0   10T    7T     3T   70%
/dev/grid/node-x1-y1   10T    0T    10T    0%
/dev/grid/node-x1-y2   10T    9T     1T   90%
/dev/grid/node-x2-y0   10T    6T     4T   60%
/dev/grid/node-x2-y1   10T    8T     2T   80%
/dev/grid/node-x2-y2   10T    9T     1T   90%
"""

nodes_22 = parsear_input_dia22(INPUT_DATA_22)

# Parte 1
resultado_22_p1 = resolver_dia22_parte1(nodes_22)

# Parte 2
# La heurística de la Parte 2 solo funciona si la simulación visual 
# muestra que el camino del Empty Node no tiene grandes obstáculos.
# Usando la fórmula (BFS + 5 * X)
resultado_22_p2 = resolver_dia22_parte2(nodes_22) 

print(f"\n--- Día 22, Resultados ---")
print(f"Parte 1 (Pares viables): {resultado_22_p1}")
print(f"Parte 2 (Mínimo de pasos): {resultado_22_p2}")