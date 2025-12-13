import re
import math
from functools import reduce

# Helper para calcular el LCM si tu versión de Python es < 3.9
# Si usas Python 3.9 o superior, se usará la función nativa math.lcm
try:
    lcm = math.lcm
except AttributeError:
    # Implementación de lcm para versiones anteriores a Python 3.9
    def lcm(a, b):
        return abs(a*b) // math.gcd(a, b) if a and b else 0
    # Función para calcular LCM de una lista de números (no estrictamente necesaria aquí, pero útil)
    math.lcm = lambda *args: reduce(lcm, args, 1)


def parsear_input_dia15(input_data, incluir_disco_7=False):
    """
    Parsea la entrada para obtener las propiedades de los discos.
    Añade el disco extra para la Parte 2 si se especifica.
    """
    # Expresión regular para extraer los números:
    # Índice del disco, Posiciones totales (P), Posición inicial (I)
    pattern = re.compile(r"Disc #(\d+) has (\d+) positions; at time=0, it is at position (\d+).")
    
    discs = []
    for line in input_data.strip().split('\n'):
        if not line:
            continue
        match = pattern.search(line)
        if match:
            # i = índice del disco (ej. 1, 2, 3...)
            # P = Posiciones totales (módulo)
            # I = Posición inicial
            discs.append({
                'index': int(match.group(1)),
                'positions': int(match.group(2)),
                'initial_position': int(match.group(3))
            })

    if incluir_disco_7:
        # Añadir el disco de la Parte 2: Disc #7, 11 posiciones, pos. inicial 0
        discs.append({
            'index': 7,
            'positions': 11,
            'initial_position': 0
        })
        
    return discs


def resolver_dia15(discs):
    """
    Encuentra el menor tiempo de inicio (t_inicio) que satisface 
    todas las condiciones de congruencia.
    """
    
    t_inicio = 0
    step = 1  # El incremento de búsqueda. Se actualizará con el LCM.
    
    for disc in discs:
        P = disc['positions']
        I = disc['initial_position']
        i = disc['index']
        
        # La condición es: (I + t_inicio + i) % P == 0
        # Reescrito como congruencia: t_inicio % P == -(I + i) % P
        # Buscamos el resto que t_inicio debe tener:
        
        # El tiempo de llegada al disco 'i' debe ser P - I
        # (porque (I + t_llegada) % P debe ser 0, entonces t_llegada % P debe ser (P - I) % P)
        # El tiempo de llegada es t_inicio + i.
        # Por lo tanto, (t_inicio + i) % P == (P - I) % P
        # t_inicio % P == ((P - I) - i) % P
        
        target_remainder = (P - (I + i)) % P
        
        # Bucle de búsqueda: Buscar el próximo t_inicio que satisfaga la congruencia
        # para el disco actual y que sea compatible con los discos anteriores (múltiplo de 'step')
        while t_inicio % P != target_remainder:
            t_inicio += step
            
        # Actualizar el 'step' para el próximo disco. 
        # El nuevo step es el LCM del step actual y las posiciones del disco P.
        step = math.lcm(step, P)
        
    return t_inicio

# --- Ejecución ---
try:
    with open('input.txt', 'r') as f:
        INPUT_DATA = f.read() 
except FileNotFoundError:
    print("¡Advertencia! 'input.txt' no encontrado. Usando datos de ejemplo.")
    INPUT_DATA = """
Disc #1 has 5 positions; at time=0, it is at position 4.
Disc #2 has 2 positions; at time=0, it is at position 1.
"""

# Parte 1
discs_p1 = parsear_input_dia15(INPUT_DATA, incluir_disco_7=False)
resultado_p1 = resolver_dia15(discs_p1)
print(f"--- Día 15, Parte 1 ---")
print(f"El menor tiempo de inicio para la Parte 1 es: {resultado_p1}")

# Parte 2 (Añadir el disco extra)
discs_p2 = parsear_input_dia15(INPUT_DATA, incluir_disco_7=True)
resultado_p2 = resolver_dia15(discs_p2)
print(f"\n--- Día 15, Parte 2 ---")
print(f"El menor tiempo de inicio para la Parte 2 es: {resultado_p2}")