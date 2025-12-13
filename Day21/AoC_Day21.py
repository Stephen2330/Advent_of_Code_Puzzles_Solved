import re
from itertools import permutations

# --- Funciones de Operación ---

def apply_op(password, op):
    """Aplica la operación 'op' a la 'password'."""
    p = list(password)
    m = re.match(r'swap position (\d+) with position (\d+)', op)
    if m:
        i, j = int(m.group(1)), int(m.group(2))
        p[i], p[j] = p[j], p[i]
        return "".join(p)

    m = re.match(r'swap letter ([a-z]) with letter ([a-z])', op)
    if m:
        x, y = m.group(1), m.group(2)
        i, j = p.index(x), p.index(y)
        p[i], p[j] = p[j], p[i]
        return "".join(p)

    m = re.match(r'rotate (left|right) (\d+) steps?', op)
    if m:
        direction, steps = m.group(1), int(m.group(2))
        L = len(p)
        steps = steps % L # Normalizar
        if direction == 'left':
            return "".join(p[steps:] + p[:steps])
        else:
            return "".join(p[L-steps:] + p[:L-steps])
            
    m = re.match(r'rotate based on position of letter ([a-z])', op)
    if m:
        x = m.group(1)
        i = p.index(x)
        # Rotación: 1 + i + (1 si i >= 4)
        rotations = 1 + i + (1 if i >= 4 else 0)
        L = len(p)
        rotations = rotations % L
        # Es una rotación a la DERECHA
        return "".join(p[L-rotations:] + p[:L-rotations])

    m = re.match(r'reverse positions (\d+) through (\d+)', op)
    if m:
        i, j = int(m.group(1)), int(m.group(2))
        # Revertir el sub-arreglo de i a j (ambos inclusive)
        p[i:j+1] = reversed(p[i:j+1])
        return "".join(p)

    m = re.match(r'move position (\d+) to position (\d+)', op)
    if m:
        x, y = int(m.group(1)), int(m.group(2))
        char = p.pop(x) # Remover de X
        p.insert(y, char) # Insertar en Y
        return "".join(p)

    raise ValueError(f"Operación no reconocida: {op}")


def solve_part1_dia21(initial_password, operations):
    """Aplica las operaciones en orden."""
    current_pass = initial_password
    for op in operations:
        current_pass = apply_op(current_pass, op)
    return current_pass

def solve_part2_dia21(target_password, operations):
    """
    Parte 2: Encontrar la permutación inicial que resulta en 'target_password'.
    Como la longitud es 8, podemos intentar todas las 8! = 40320 permutaciones 
    y verificar cuál funciona (más simple que implementar la reversa de 'rotate based').
    """
    target_letters = sorted(list(target_password)) # Las letras deben ser las mismas
    
    # Iterar sobre todas las 8! = 40320 permutaciones posibles
    for initial_p_list in permutations(target_letters):
        initial_p = "".join(initial_p_list)
        
        # Aplicar las operaciones directas
        final_p = solve_part1_dia21(initial_p, operations)
        
        if final_p == target_password:
            return initial_p
            
    return "Not Found" # No debería pasar

# --- Ejecución ---
try:
    with open('input.txt', 'r') as f:
        OPERATIONS = [line.strip() for line in f if line.strip()]
except FileNotFoundError:
    print("¡Advertencia! 'input.txt' no encontrado para el Día 21. Usando ejemplo.")
    OPERATIONS = ["swap position 4 with position 0",
                  "swap letter d with letter b",
                  "reverse positions 0 through 4",
                  "rotate left 1 step",
                  "move position 1 to position 4",
                  "move position 3 to position 0",
                  "rotate based on position of letter b",
                  "rotate based on position of letter d"]

# Parámetros del problema
INITIAL_PASS = "abcdefgh"
TARGET_PASS = "fbgdceah" # El resultado de la Parte 1 (si no lo tienes, usa uno genérico)

# Parte 1
resultado_p1 = solve_part1_dia21(INITIAL_PASS, OPERATIONS)

# Parte 2
# Si no conoces el target real, usa uno genérico.
# Si estás resolviendo AoC, 'fbgdceah' debe ser tu password de entrada.
resultado_p2 = solve_part2_dia21(TARGET_PASS, OPERATIONS)

print(f"\n--- Día 21, Resultados ---")
print(f"Parte 1 (Final de '{INITIAL_PASS}'): {resultado_p1}")
print(f"Parte 2 (Inicial para '{TARGET_PASS}'): {resultado_p2}")