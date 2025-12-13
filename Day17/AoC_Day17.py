import hashlib
from collections import deque

def generar_hash(salt, path):
    """Calcula el hash MD5 de salt + path."""
    data = (salt + path).encode('utf-8')
    return hashlib.md5(data).hexdigest()

def puertas_abiertas(hash_str):
    """
    Retorna una tupla booleana (Up, Down, Left, Right) indicando 
    qué puertas están abiertas basadas en los primeros 4 caracteres del hash.
    """
    # Los caracteres 'b' a 'f' indican puerta abierta
    open_chars = 'bcdef'
    return (
        hash_str[0] in open_chars, # Up
        hash_str[1] in open_chars, # Down
        hash_str[2] in open_chars, # Left
        hash_str[3] in open_chars  # Right
    )

def resolver_dia17(passcode):
    """
    Utiliza BFS para encontrar el camino más corto (Parte 1) 
    y la longitud del camino más largo (Parte 2).
    """
    # Coordenadas (y, x), (Path, Hash)
    # y=0, x=0 es la salida. y=3, x=3 es el objetivo.
    start_pos = (0, 0)
    target_pos = (3, 3)
    
    # Cola para BFS: (y, x, path_string)
    queue = deque([(0, 0, "")])
    
    shortest_path = None
    longest_path_len = 0
    
    # BFS: Explorar caminos por longitud (camino más corto primero)
    while queue:
        y, x, path = queue.popleft()
        
        # Objetivo alcanzado
        if (y, x) == target_pos:
            if shortest_path is None:
                shortest_path = path # Primera vez que llegamos (camino más corto)
            
            # Parte 2: Seguimos buscando caminos hasta que la cola esté vacía
            longest_path_len = max(longest_path_len, len(path))
            continue # No expandimos más desde el objetivo
        
        # Obtener el hash y determinar qué puertas están abiertas
        hash_value = generar_hash(passcode, path)
        up_open, down_open, left_open, right_open = puertas_abiertas(hash_value)
        
        # Intentar movimientos: (dy, dx, door_is_open, move_char)
        moves = [
            (-1, 0, up_open, 'U'),   # Up
            ( 1, 0, down_open, 'D'), # Down
            ( 0,-1, left_open, 'L'),  # Left
            ( 0, 1, right_open, 'R')  # Right
        ]
        
        for dy, dx, is_open, move_char in moves:
            if is_open:
                new_y, new_x = y + dy, x + dx
                
                # Verificar límites de la cuadrícula (4x4, de 0 a 3)
                if 0 <= new_y <= 3 and 0 <= new_x <= 3:
                    new_path = path + move_char
                    queue.append((new_y, new_x, new_path))
                    
    return shortest_path, longest_path_len

# --- Ejecución ---
try:
    with open('input.txt', 'r') as f:
        PASSCODE = f.read().strip() 
except FileNotFoundError:
    print("¡Advertencia! 'input.txt' no encontrado. Usando passcode de ejemplo.")
    PASSCODE = "hijkl"

shortest_path, longest_path_len = resolver_dia17(PASSCODE)

print(f"--- Día 17, Resultados ---")
print(f"Passcode: '{PASSCODE}'")
print(f"Parte 1 (Camino más corto): {shortest_path}")
print(f"Parte 2 (Longitud del camino más largo): {longest_path_len}")