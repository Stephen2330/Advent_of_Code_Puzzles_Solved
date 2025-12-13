def parsear_rangos(input_data):
    """Parsea el input y retorna una lista de tuplas (inicio, fin)."""
    ranges = []
    for line in input_data.strip().split('\n'):
        if line:
            start, end = map(int, line.split('-'))
            ranges.append((start, end))
    return ranges

def resolver_dia20(input_data):
    """
    Resuelve el problema consolidando rangos para encontrar la IP más baja
    y el total de IPs permitidas.
    """
    raw_ranges = parsear_rangos(input_data)
    
    # 1. Ordenar por el inicio del rango
    sorted_ranges = sorted(raw_ranges, key=lambda x: x[0])
    
    # Límite superior del universo IP (2^32 - 1)
    MAX_IP = 4294967295
    
    # Consolidación inicial
    consolidated = []
    current_start, current_end = sorted_ranges[0]
    
    for next_start, next_end in sorted_ranges[1:]:
        # Si el siguiente rango se superpone o toca (NextStart <= CurrentEnd + 1)
        if next_start <= current_end + 1:
            # Extender el fin del rango actual (tomar el máximo)
            current_end = max(current_end, next_end)
        else:
            # El rango actual ha terminado. Guardarlo y empezar uno nuevo.
            consolidated.append((current_start, current_end))
            current_start, current_end = next_start, next_end
            
    # Añadir el último rango consolidado
    consolidated.append((current_start, current_end))
    
    # --- Parte 1: Encontrar la IP más baja permitida ---
    
    # La primera IP permitida es la que sigue inmediatamente al final del primer rango bloqueado.
    # El primer rango debe empezar en 0. Si no, la respuesta sería 0.
    
    if consolidated[0][0] != 0:
        # Esto no debería pasar con los inputs típicos, pero es el caso teórico.
        lowest_allowed_ip = 0
    else:
        # La IP permitida es el final del primer rango + 1
        lowest_allowed_ip = consolidated[0][1] + 1
    
    # --- Parte 2: Contar el total de IPs permitidas ---
    
    total_allowed_ips = 0
    
    # 1. Contar el espacio entre los rangos bloqueados consolidados
    for i in range(1, len(consolidated)):
        prev_end = consolidated[i-1][1]
        current_start = consolidated[i][0]
        
        # El número de IPs permitidas es (CurrentStart - PrevEnd - 1)
        # Aseguramos que current_start > prev_end + 1 (de lo contrario, estarían fusionados)
        gap_size = current_start - prev_end - 1
        total_allowed_ips += gap_size
        
    # 2. Contar el espacio después del último rango bloqueado
    last_end = consolidated[-1][1]
    if last_end < MAX_IP:
        # El número de IPs permitidas es (MAX_IP - LastEnd)
        total_allowed_ips += MAX_IP - last_end
        
    return lowest_allowed_ip, total_allowed_ips

# --- Ejecución ---
try:
    with open('input.txt', 'r') as f:
        INPUT_DATA_20 = f.read() 
except FileNotFoundError:
    print("¡Advertencia! 'input.txt' no encontrado para el Día 20. Usando ejemplo.")
    INPUT_DATA_20 = "5-8\n0-2\n4-7"

ip_p1, ip_p2 = resolver_dia20(INPUT_DATA_20)

print(f"\n--- Día 20, Resultados ---")
print(f"Parte 1 (IP más baja permitida): {ip_p1}")
print(f"Parte 2 (Total de IPs permitidas): {ip_p2}")