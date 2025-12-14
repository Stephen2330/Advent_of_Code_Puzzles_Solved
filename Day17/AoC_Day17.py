#!/usr/bin/env python3

import os
import pathlib
import sys
from collections import defaultdict

# Asumo que tu módulo intcode es funcional.
# Lo reemplazo aquí con una versión Intcode de defaultdict por si acaso tu 'aoc.intcode' da problemas.

# ================== CLASE INTCODE (Para autoejecución) ==================
# Si tu módulo 'aoc.intcode' funciona, puedes dejarlo. Si no, usa esta versión:

class IntCode:
    R_HALT = 99
    R_OUTPUT = 4
    R_INPUT = 3

    def __init__(self, codes):
        self.mem = defaultdict(int)
        for i, v in enumerate(codes):
            self.mem[i] = v
        self.ip = 0
        self.rb = 0
        self._input_buffer = []
        self._output_buffer = []

    def edit(self, addr, val):
        self.mem[addr] = val

    def write(self, val):
        self._input_buffer.append(val)

    def read(self):
        return self._output_buffer.pop(0) if self._output_buffer else None

    def run(self):
        while True:
            opcode = self.mem[self.ip] % 100
            modes = [(self.mem[self.ip] // (10 ** (i + 2))) % 10 for i in range(3)]

            def get_addr(idx):
                mode = modes[idx - 1]
                addr = self.mem[self.ip + idx]
                if mode == 0: return addr
                if mode == 2: return self.rb + addr
                raise Exception("Address in immediate mode")

            def get_val(idx):
                mode = modes[idx - 1]
                addr = self.mem[self.ip + idx]
                if mode == 0: return self.mem[addr]
                if mode == 1: return addr
                if mode == 2: return self.mem[self.rb + addr]

            if opcode == 99: return self.R_HALT

            elif opcode == 1: # ADD
                self.mem[get_addr(3)] = get_val(1) + get_val(2)
                self.ip += 4
            elif opcode == 2: # MUL
                self.mem[get_addr(3)] = get_val(1) * get_val(2)
                self.ip += 4
            elif opcode == 3: # INPUT
                if not self._input_buffer: return self.R_INPUT
                self.mem[get_addr(1)] = self._input_buffer.pop(0)
                self.ip += 2
            elif opcode == 4: # OUTPUT
                self._output_buffer.append(get_val(1))
                self.ip += 2
                return self.R_OUTPUT
            elif opcode == 5: # JIT
                self.ip = get_val(2) if get_val(1) != 0 else self.ip + 3
            elif opcode == 6: # JIF
                self.ip = get_val(2) if get_val(1) == 0 else self.ip + 3
            elif opcode == 7: # LT
                self.mem[get_addr(3)] = 1 if get_val(1) < get_val(2) else 0
                self.ip += 4
            elif opcode == 8: # EQ
                self.mem[get_addr(3)] = 1 if get_val(1) == get_val(2) else 0
                self.ip += 4
            elif opcode == 9: # ADJ RB
                self.rb += get_val(1)
                self.ip += 2
            else:
                raise Exception(f"Opcode desconocido: {opcode}")

# ================== RESTO DEL CÓDIGO (CON AJUSTES EN find_repeat) ==================

MAX_REGISTER_LENGTH = 20

class Scaffold:
    # (Tu clase Scaffold, sin cambios)
    dirs = { "^": -1j, "v": 1j, "<": -1, ">": 1}

    @classmethod
    def init_from_str(cls, s):
        self = Scaffold()

        rows = s.strip().split("\n")
        for y, row in enumerate(rows):
            for x, char in enumerate(row):
                p = x + y * 1j
                if char != ".":
                    self.grid[p] = "#"
                if char in {"^", "v", "<", ">"}:
                    self.bot = [p, self.dirs[char]]

        self.min_x = int(min([p.real for p in self.grid.keys()])) if self.grid else 0
        self.max_x = int(max([p.real for p in self.grid.keys()])) if self.grid else 0
        self.min_y = int(min([p.imag for p in self.grid.keys()])) if self.grid else 0
        self.max_y = int(max([p.imag for p in self.grid.keys()])) if self.grid else 0

        return self

    def __init__(self):
        self.grid = {}
        self.bot = None

    def __str__(self):
        dir_chars = {v: k for k, v in self.dirs.items()}
        return "\n".join(
            "".join(self.grid.get(x + y * 1j, " ")
            if self.bot[0] != x + y * 1j else dir_chars[self.bot[1]]
            for x in range(self.min_x, self.max_x + 1))
            for y in range(self.min_y, self.max_y + 1))

    def intersections(self):
        intersections = []

        for p in self.grid:
            # Debe ser parte del andamio
            if self.grid[p] != "#":
                continue
            
            # Chequea si tiene 4 vecinos de andamio (esquina no cuenta como intersección)
            adj = sum(1 for d in self.dirs.values() if self.grid.get(p + d) == "#")
            if adj >= 3: # 3 o 4 vecinos de andamio lo hacen una intersección
                intersections.append(p)

        return intersections

    def alignment_parameter(self, p):
        return int(p.real * p.imag)

    def path(self):
        # Re-inicializar el bot para la trayectoria
        # Nota: Tu implementación original con self.bot = [p, dir] asume que el bot está
        # en la posición inicial del mapa, lo cual es correcto.
        
        path = []
        steps = 0

        while True:
            # 1. Intenta avanzar
            if self.bot[0] + self.bot[1] in self.grid:
                steps += 1
                self.bot[0] += self.bot[1]
                continue
            
            # 2. Si no avanza, registra los pasos
            if steps > 0:
                path.append(str(steps))
                steps = 0

            # 3. Intenta girar a la izquierda
            if self.bot[0] + self.bot[1] * -1j in self.grid:
                self.bot[1] *= -1j # Rotación 90° izquierda
                path.append("L")
                continue
            
            # 4. Intenta girar a la derecha
            elif self.bot[0] + self.bot[1] * 1j in self.grid:
                self.bot[1] *= 1j # Rotación 90° derecha
                path.append("R")
                continue
            
            # 5. Fin del camino
            else:
                break
        
        return path


def get_scaffold(codes):
    data = ""
    computer = IntCode(codes)

    while True:
        res = computer.run()
        if res == IntCode.R_HALT:
            break

        elif res == IntCode.R_OUTPUT:
            data += chr(computer.read())

    return Scaffold.init_from_str(data)


def drive_bot(codes, main, registers):
    computer = IntCode(codes)
    computer.edit(0, 2)

    # El formato debe ser cadena + \n
    inputs = \
        [ord(x) for x in main] + [ord("\n")] + \
        [ord(x) for x in registers[0]] + [ord("\n")] + \
        [ord(x) for x in registers[1]] + [ord("\n")] + \
        [ord(x) for x in registers[2]] + [ord("\n")] + \
        [ord("n")] + [ord("\n")]

    data = 0
    while True:
        res = computer.run()
        if res == IntCode.R_HALT:
            break

        elif res == IntCode.R_INPUT:
            if not inputs:
                 # Esto no debería pasar si las rutinas son correctas
                raise Exception("Robot pidiendo input sin datos restantes")
            computer.write(inputs.pop(0))

        elif res == IntCode.R_OUTPUT:
            data = computer.read()
            # Opcional: imprimir el output en ASCII si data < 128 (para debug)

    return data


# Modificación clave aquí
def find_repeat(path, registers=[], sequence=[]):
    
    # 1. Check current sequence for matches
    cleared_path = path[:]
    cleared_sequence = sequence[:]

    # Aplicar las sustituciones que ya tenemos
    while True:
        did_substitute = False
        
        # Iterar sobre las rutinas existentes (A, B, C)
        for i, prev_register in enumerate(registers):
            if not prev_register: continue
            
            prev_len = len(prev_register)
            if len(cleared_path) >= prev_len and cleared_path[:prev_len] == prev_register:
                cleared_path = cleared_path[prev_len:]
                cleared_sequence.append(i)
                did_substitute = True
                break # Re-evaluar la ruta desde el inicio de nuevo
        
        if not did_substitute:
            break

    # Caso base: Éxito
    if not cleared_path:
        # La rutina principal debe tener máximo 10 llamadas (20 caracteres)
        main_routine_str = ",".join(chr(x + ord('A')) for x in cleared_sequence)
        if len(main_routine_str) <= MAX_REGISTER_LENGTH:
            return (True, registers, cleared_sequence)
        
        return (False, None, None) # Éxito, pero Main muy largo

    # Caso base: Fracaso
    if len(registers) == 3:
        return (False, None, None)

    # Recorte: Intentar nuevas rutinas (el nuevo patrón es cleared_path)
    
    # Longitud máxima para un nuevo registro (20 caracteres, y debe terminar en movimiento)
    max_path_len = len(cleared_path)
    max_char_len = MAX_REGISTER_LENGTH
    
    # Empezar a buscar desde el más largo (hasta 10 elementos R/L,N)
    for path_len in range(max_path_len, 0, -1):
        
        current_register_list = cleared_path[:path_len]
        current_register_str = ",".join(current_register_list)
        
        if len(current_register_str) > max_char_len:
            continue
            
        # Un registro debe ser al menos R,N (4 chars) o L,N (4 chars).
        # Asegurarse de que el nuevo registro no es vacío
        if not current_register_list:
             continue
        
        # Una rutina debe terminar después de un movimiento de N pasos (es decir, en un número)
        # Esto simplifica la búsqueda
        if current_register_list[-1] in {'R', 'L'}:
            continue
            
        # Backtracking: Intentar con este nuevo registro
        res, matches, seq = find_repeat(
            cleared_path, 
            registers + [current_register_list], 
            cleared_sequence.copy()
        )
        if res:
            return res, matches, seq

    # Si se llegó aquí, no se encontró una rutina válida en este nivel
    return False, None, None


def run():
    # Asumo que tienes aoc.inputfile()
    # Si no, simplemente haz: input_file = "input.txt"
    try:
        input_file = pathlib.Path(__file__).resolve().parent / 'input.txt'
        with open(input_file) as f:
            program = f.read().strip()
    except FileNotFoundError:
        print("Error: No se encontró 'input.txt'.")
        sys.exit(1)

    codes = [int(x) for x in program.split(",")]

    # --- PARTE 1 ---
    scaffold = get_scaffold(codes)
    print(f"--- MAPA ---\n{scaffold}\n")

    intersections = scaffold.intersections()
    alignments = sum(scaffold.alignment_parameter(x) for x in intersections)
    print(f"Sum of alignment parameters (Parte 1): {alignments}")

    # --- PARTE 2: Automatización ---
    full_path = scaffold.path()
    
    # Limpiar cualquier paso inicial que pueda haber quedado
    if full_path and full_path[0].isdigit():
        full_path.pop(0) # El path() siempre empieza con la primera rotación (L o R)

    res, registers, sequence = find_repeat(full_path)
    
    if not res:
        print("\n!!! ERROR: No se pudo encontrar una compresión válida (Parte 2 fallida) !!!")
        print("Ruta completa:", ",".join(full_path))
        sys.exit(1)

    main = ",".join(chr(x + ord('A')) for x in sequence)
    regcode = [",".join(x) for x in registers]

    print("\n--- RUTINAS CALCULADAS ---")
    print(f"Main: {main} (Len: {len(main)})")
    print(f"A:    {regcode[0]} (Len: {len(regcode[0])})")
    print(f"B:    {regcode[1]} (Len: {len(regcode[1])})")
    print(f"C:    {regcode[2]} (Len: {len(regcode[2])})")

    dust = drive_bot(codes, main, regcode)
    print(f"\nDust collected (Parte 2): {dust}")


if __name__ == '__main__':
    # Asegúrate de que el path a 'lib' y 'input.txt' es correcto,
    # o comenta las líneas de `sys.path.append` si no usas aoc.py
    run()
    sys.exit(0)