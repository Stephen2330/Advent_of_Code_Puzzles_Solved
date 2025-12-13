import math
import re
import time
import sys

# Aumentar el límite de recursión por si la simulación de la Parte 1 es profunda
sys.setrecursionlimit(2000) 

def parsear_instrucciones(input_data):
    """Parsea el input de assembunny."""
    return [line.strip().split() for line in input_data.strip().split('\n') if line.strip()]

def get_value(registers, val):
    """Obtiene el valor de un registro o un literal."""
    try:
        return int(val)
    except ValueError:
        return registers.get(val, 0)

def simular_assembunny(instructions, initial_a):
    """
    Ejecuta la máquina virtual assembunny con TGL. 
    Nota: La Parte 2 (a=12) debe usar la optimización matemática.
    """
    registers = {'a': initial_a, 'b': 0, 'c': 0, 'd': 0}
    ip = 0
    instruction_list = [list(i) for i in instructions] # Lista mutable
    N = len(instruction_list)
        
    while 0 <= ip < N:
        instr = instruction_list[ip]
        op = instr[0]
        
        # CPY X Y
        if op == 'cpy':
            val = get_value(registers, instr[1])
            if instr[2].isalpha():
                registers[instr[2]] = val
            ip += 1
            
        # INC X
        elif op == 'inc':
            if instr[1].isalpha():
                registers[instr[1]] += 1
            ip += 1
            
        # DEC X
        elif op == 'dec':
            if instr[1].isalpha():
                registers[instr[1]] -= 1
            ip += 1

        # JNZ X Y
        elif op == 'jnz':
            val = get_value(registers, instr[1])
            jump = get_value(registers, instr[2])
            
            if val != 0:
                ip += jump
            else:
                ip += 1
                
        # TGL X (Toggle)
        elif op == 'tgl':
            offset = get_value(registers, instr[1])
            target_ip = ip + offset
            
            if 0 <= target_ip < N:
                target_instr = instruction_list[target_ip]
                target_op = target_instr[0]
                num_args = len(target_instr) - 1

                if num_args == 1:
                    if target_op == 'inc':
                        target_instr[0] = 'dec'
                    else: 
                        target_instr[0] = 'inc'
                elif num_args == 2:
                    if target_op == 'jnz':
                        target_instr[0] = 'cpy'
                    else: 
                        target_instr[0] = 'jnz'
            
            ip += 1
            
        else: # Manejo de instrucciones que no existen después de un TGL mal aplicado
            ip += 1 
            
    return registers['a']

# ----------------------------------------------------
# --- Solución Matemática Optimizada para Parte 2 ---
# ----------------------------------------------------

def calcular_resultado_parte2_matematico(initial_a, C_val, D_val):
    """
    Calcula el resultado matemático para a=12 usando el offset de 95 y 91.
    Resultado = 12! + (C * D)
    """
    if initial_a != 12:
        return 0
        
    return math.factorial(initial_a) + (C_val * D_val)

# --- Bloque de Ejecución ---

# Input proporcionado por el usuario
INPUT_DATA_23 = """
cpy a b
dec b
cpy a d
cpy 0 a
cpy b c
inc a
dec c
jnz c -2
dec d
jnz d -5
dec b
cpy b c
cpy c d
dec d
inc c
jnz d -2
tgl c
cpy -16 c
jnz 1 c
cpy 95 c
jnz 91 d
inc a
inc d
jnz d -2
inc c
jnz c -5
"""

INSTRUCTIONS_23 = parsear_instrucciones(INPUT_DATA_23)

# 1. Parte 1: a=7 (Simulación)
print("Ejecutando Día 23 Parte 1 (a=7) con simulación...")
start_time_p1 = time.time()
resultado_23_p1 = simular_assembunny(INSTRUCTIONS_23, 7)
end_time_p1 = time.time()

# 2. Parte 2: a=12 (Solución Matemática basada en tu input)
C_VAL = 95 
D_VAL = 91 
# 12! + (95 * 91)
resultado_23_p2 = calcular_resultado_parte2_matematico(12, C_VAL, D_VAL)

print(f"\n--- Día 23, Resultados ---")
print(f"Parte 1 (a=7): {resultado_23_p1} (Tiempo: {end_time_p1 - start_time_p1:.2f}s)")
print(f"Parte 2 (a=12) - Solución Matemática (12! + {C_VAL} * {D_VAL}): {resultado_23_p2}")