def generar_siguiente_fila(fila_actual):
    """
    Genera la siguiente fila de baldosas basada en las reglas.
    """
    nueva_fila = []
    
    # La fila debe ser tratada como si tuviera baldosas seguras ('.') en los bordes
    # Esto facilita la comprobación de los vecinos de los extremos.
    # Ejemplo: Si fila_actual = "^.^", padded_fila = ".^.^."
    padded_fila = '.' + fila_actual + '.'
    
    # El tamaño de la nueva fila es el mismo que la fila actual
    for i in range(1, len(padded_fila) - 1):
        # Vecinos: i-1 (Izquierda), i (Centro), i+1 (Derecha)
        left = padded_fila[i-1]
        center = padded_fila[i]
        right = padded_fila[i+1]
        
        # La baldosa es una trampa ('^') si cumple con las reglas:
        # 1. ^^.
        # 2. .^^
        # 3. ^..
        # 4. ..^
        is_trap = (left == '^' and center == '^' and right == '.') or \
                  (left == '.' and center == '^' and right == '^') or \
                  (left == '^' and center == '.' and right == '.') or \
                  (left == '.' and center == '.' and right == '^')
        
        if is_trap:
            nueva_fila.append('^')
        else:
            nueva_fila.append('.')
            
    return "".join(nueva_fila)

def resolver_dia18(initial_row, total_rows):
    """
    Simula la generación de filas y cuenta las baldosas seguras.
    """
    safe_tiles_count = 0
    current_row = initial_row
    
    for row_num in range(total_rows):
        # 1. Contar baldosas seguras en la fila actual
        safe_tiles_count += current_row.count('.')
        
        # 2. Generar la siguiente fila
        current_row = generar_siguiente_fila(current_row)
        
    return safe_tiles_count

# --- Ejecución ---
try:
    with open('input.txt', 'r') as f:
        INITIAL_ROW = f.read().strip() 
except FileNotFoundError:
    print("¡Advertencia! 'input.txt' no encontrado. Usando fila de ejemplo.")
    INITIAL_ROW = ".^^.^.^^^^"

# Parámetros oficiales del problema
ROWS_P1 = 40
ROWS_P2 = 400000

# Parte 1
resultado_p1 = resolver_dia18(INITIAL_ROW, ROWS_P1)

# Parte 2
# La simulación es eficiente, así que ejecutamos directamente para 400k filas
resultado_p2 = resolver_dia18(INITIAL_ROW, ROWS_P2)

print(f"\n--- Día 18, Resultados ---")
print(f"Fila inicial: '{INITIAL_ROW}'")
print(f"Parte 1 (Seguras en {ROWS_P1} filas): {resultado_p1}")
print(f"Parte 2 (Seguras en {ROWS_P2} filas): {resultado_p2}")