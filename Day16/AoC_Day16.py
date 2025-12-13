def dragon_curve_step(a):
    """
    Realiza un paso de expansión de la curva del dragón: a -> a + '0' + b'
    donde b' es a invertido y bits negados.
    """
    # 1. Invertir y Negar (Operación B')
    # Usamos una comprensión de lista para acelerar ligeramente la negación
    b_prime = "".join(['1' if char == '0' else '0' for char in reversed(a)])
    
    # 2. Expansión: A + '0' + B'
    return a + '0' + b_prime

def generate_dragon_data(initial_state, required_length):
    """
    Genera la secuencia binaria de la curva del dragón hasta alcanzar 
    o superar la longitud requerida.
    """
    data = initial_state
    
    # Bucle de expansión
    while len(data) < required_length:
        data = dragon_curve_step(data)
    
    # Recortar a la longitud exacta y retornar
    return data[:required_length]

def calculate_checksum(data):
    """
    Calcula el checksum iterativamente hasta que la longitud sea impar.
    """
    checksum = data
    
    # Repetir mientras la longitud sea par
    while len(checksum) % 2 == 0:
        next_checksum = []
        # Recorrer la cadena de 2 en 2
        for i in range(0, len(checksum), 2):
            char1 = checksum[i]
            char2 = checksum[i+1]
            
            # Regla: 
            # - Si son iguales ('00' o '11'), el resultado es '1'.
            # - Si son diferentes ('01' o '10'), el resultado es '0'.
            if char1 == char2:
                next_checksum.append('1')
            else:
                next_checksum.append('0')
        
        checksum = "".join(next_checksum)
        
    return checksum

def resolver_dia16(initial_state, part1_len, part2_len):
    
    # --- Parte 1 ---
    data1 = generate_dragon_data(initial_state, part1_len)
    checksum1 = calculate_checksum(data1)
    
    # --- Parte 2 ---
    print(f"\n--- Día 16, Parte 2 ---")
    print(f"Generando {part2_len} caracteres de datos. Esto tardará un tiempo considerable...")
    
    # Nota: El cuello de botella está aquí debido a las repetidas concatenaciones
    # de cadenas grandes. En Python, esto es O(N * log(N)) o peor, donde N=35M.
    data2 = generate_dragon_data(initial_state, part2_len)
    checksum2 = calculate_checksum(data2)
    
    return checksum1, checksum2

# --- Ejecución ---
# Leer el estado inicial del archivo
try:
    with open('input.txt', 'r') as f:
        # Asume que el input es solo la cadena binaria inicial en la primera línea
        INITIAL_STATE = f.read().strip() 
except FileNotFoundError:
    print("¡Advertencia! 'input.txt' no encontrado. Usando estado inicial de ejemplo.")
    INITIAL_STATE = "10000" # Ejemplo de AoC

# Parámetros oficiales del problema
TARGET_LENGTH_P1 = 272
TARGET_LENGTH_P2 = 35651584

print(f"\nEstado inicial (Salt): '{INITIAL_STATE}'")

# Resolver ambas partes
checksum_p1, checksum_p2 = resolver_dia16(INITIAL_STATE, TARGET_LENGTH_P1, TARGET_LENGTH_P2)

print(f"--- Día 16, Resultados ---")
print(f"Checksum para la longitud {TARGET_LENGTH_P1}: {checksum_p1}")
print(f"Checksum para la longitud {TARGET_LENGTH_P2}: {checksum_p2}")