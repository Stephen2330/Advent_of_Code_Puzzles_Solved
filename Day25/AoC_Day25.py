import sys
# Aumentar el límite de recursión para las simulaciones largas, si es necesario
# sys.setrecursionlimit(3000) 

def parsear_instrucciones(input_data):
    """Parsea el input de assembunny."""
    return [line.strip().split() for line in input_data.strip().split('\n') if line.strip()]

def get_value(registers, val):
    """Obtiene el valor de un registro o un literal."""
    try:
        return int(val)
    except ValueError:
        return registers.get(val, 0)

def simular_assembunny_dia25(instructions, initial_a, max_output_len=20):
    """
    Simula la máquina virtual, incluyendo la instrucción 'out' y 
    verificando la señal de reloj.
    """
    registers = {'a': initial_a, 'b': 0, 'c': 0, 'd': 0}
    ip = 0
    N = len(instructions)
    output_signal = []
    expected_signal = 0 # Alterna entre 0 y 1
    
    # Las instrucciones son inmutables para esta simulación
    instruction_list = instructions 
    
    while 0 <= ip < N:
        instr = instruction_list[ip]
        op = instr[0]
        
        # CPY, INC, DEC, JNZ son iguales a los días anteriores

        if op == 'cpy':
            val = get_value(registers, instr[1])
            if instr[2].isalpha():
                registers[instr[2]] = val
            ip += 1
            
        elif op == 'inc':
            if instr[1].isalpha():
                registers[instr[1]] += 1
            ip += 1
            
        elif op == 'dec':
            if instr[1].isalpha():
                registers[instr[1]] -= 1
            ip += 1

        elif op == 'jnz':
            val = get_value(registers, instr[1])
            jump = get_value(registers, instr[2])
            
            if val != 0:
                ip += jump
            else:
                ip += 1
                
        # OUT X
        elif op == 'out':
            val = get_value(registers, instr[1])
            
            # 1. Verificar la señal esperada
            if val != expected_signal:
                return False, output_signal # Falla
            
            # 2. Registrar y actualizar
            output_signal.append(val)
            expected_signal = 1 - expected_signal # 0 -> 1, 1 -> 0
            
            # 3. Condición de parada: Si la secuencia es lo suficientemente larga
            if len(output_signal) >= max_output_len:
                return True, output_signal # Éxito
            
            ip += 1
            
        else:
            # Instrucción TGL no está en Día 25, pero si aparece, simplemente avanzar
            ip += 1 
            
    # Si el programa termina antes de la longitud máxima
    return False, output_signal


def resolver_dia25(instructions):
    """Busca el valor inicial de 'a'."""
    a = 1 # Empezamos a probar desde 1
    
    # El valor final es un número entero
    while True:
        success, signal = simular_assembunny_dia25(instructions, a)
        
        if success:
            return a
        
        a += 1
        # Límite de seguridad para evitar bucles infinitos en caso de error
        if a > 10000:
            return "No se encontró una solución en los primeros 10000 intentos."


# --- Ejecución ---
try:
    with open('input.txt', 'r') as f:
        INSTRUCTIONS_25 = parsear_instrucciones(f.read())
except FileNotFoundError:
    print("¡Advertencia! 'input.txt' no encontrado para el Día 25.")
    # Usar un input de ejemplo que debería funcionar con a=1
    INSTRUCTIONS_25 = [['cpy', '2', 'a'], ['out', 'a'], ['inc', 'a'], ['jnz', 'a', '-2']]

# Buscar el valor inicial de 'a'
resultado_25 = resolver_dia25(INSTRUCTIONS_25)

print(f"\n--- Día 25, Resultados ---")
print(f"El valor inicial más pequeño para 'a' es: {resultado_25}")