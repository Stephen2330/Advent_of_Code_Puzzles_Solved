import math

def resolver_dia19_parte1(num_elves):
    """
    Resuelve el problema de Josephus (robar al de la izquierda).
    Fórmula: W = 2L + 1, donde N = 2^k + L.
    """
    # 1. Encontrar la mayor potencia de 2 menor o igual a N
    k = num_elves.bit_length() - 1
    power_of_2 = 1 << k  # Esto es 2**k
    
    # 2. Calcular L (el remanente)
    L = num_elves - power_of_2
    
    # 3. Calcular el ganador
    winner = 2 * L + 1
    return winner

def resolver_dia19_parte2(num_elves):
    """
    Resuelve la variante de Josephus (robar al de enfrente).
    El patrón se basa en potencias de 3.
    """
    
    # 1. Encontrar la mayor potencia de 3 menor o igual a N
    power_of_3 = 1
    while power_of_3 * 3 <= num_elves:
        power_of_3 *= 3
        
    # 2. Calcular L (el remanente)
    L = num_elves - power_of_3
    
    # 3. Calcular el ganador basado en el patrón
    if L == 0:
        # N es una potencia de 3
        winner = num_elves
    elif L <= power_of_3:
        # L <= 3^k
        # El elfo ganador es el primero que sobrevive a la eliminación inicial
        winner = L
    else:
        # L > 3^k
        # El elfo ganador es el que queda después de las eliminaciones de los 
        # primeros 3^k elfos y de sí mismo robar a través
        winner = 2 * L - power_of_3
        
    return winner

# --- Ejecución ---
try:
    with open('input.txt', 'r') as f:
        # Asume que el input es el número de elfos en la primera línea
        NUM_ELVES = int(f.read().strip()) 
except FileNotFoundError:
    print("¡Advertencia! 'input.txt' no encontrado. Usando N=5 de ejemplo.")
    NUM_ELVES = 5

# Resolver ambas partes
resultado_p1 = resolver_dia19_parte1(NUM_ELVES)
resultado_p2 = resolver_dia19_parte2(NUM_ELVES)

print(f"\n--- Día 19, Resultados ---")
print(f"Número de Elfos (N): {NUM_ELVES}")
print(f"Parte 1 (Ganador Stealing Left): {resultado_p1}")
print(f"Parte 2 (Ganador Stealing Across): {resultado_p2}")