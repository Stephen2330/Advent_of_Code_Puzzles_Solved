import random
import re
from collections import defaultdict

# -----------------------------
# Intcode Computer
# -----------------------------
class IntcodeComputer:
    def __init__(self, program):
        self.memory = defaultdict(int, enumerate(program))
        self.ip = 0
        self.rb = 0
        self.input_buffer = []
        self.output_buffer = []
        self.halted = False

    def addInputs(self, values):
        self.input_buffer.extend(values)

    def consumeOutputs(self):
        out = self.output_buffer[:]
        self.output_buffer = []
        return out

    def step(self):
        def get_param(mode, offset):
            if mode == 0:
                return self.memory[self.memory[self.ip + offset]]
            elif mode == 1:
                return self.memory[self.ip + offset]
            elif mode == 2:
                return self.memory[self.rb + self.memory[self.ip + offset]]
            else:
                raise Exception(f"Unknown mode {mode}")

        def set_param(mode, offset, value):
            if mode == 0:
                self.memory[self.memory[self.ip + offset]] = value
            elif mode == 2:
                self.memory[self.rb + self.memory[self.ip + offset]] = value
            else:
                raise Exception(f"Unknown mode {mode} for writing")

        while True:
            instr = self.memory[self.ip]
            opcode = instr % 100
            modes = [(instr // 10 ** i) % 10 for i in range(2, 5)]

            if opcode == 99:
                self.halted = True
                return
            elif opcode in (1, 2, 7, 8):
                a, b = get_param(modes[0], 1), get_param(modes[1], 2)
                if opcode == 1:
                    set_param(modes[2], 3, a + b)
                elif opcode == 2:
                    set_param(modes[2], 3, a * b)
                elif opcode == 7:
                    set_param(modes[2], 3, int(a < b))
                elif opcode == 8:
                    set_param(modes[2], 3, int(a == b))
                self.ip += 4
            elif opcode == 3:
                if not self.input_buffer:
                    return
                set_param(modes[0], 1, self.input_buffer.pop(0))
                self.ip += 2
            elif opcode == 4:
                self.output_buffer.append(get_param(modes[0], 1))
                self.ip += 2
            elif opcode in (5, 6):
                a, b = get_param(modes[0], 1), get_param(modes[1], 2)
                if (opcode == 5 and a != 0) or (opcode == 6 and a == 0):
                    self.ip = b
                else:
                    self.ip += 3
            elif opcode == 9:
                self.rb += get_param(modes[0], 1)
                self.ip += 2
            else:
                raise Exception(f"Unknown opcode {opcode} at {self.ip}")

# -----------------------------
# Load Intcode program
# -----------------------------
read = open("input.txt").read().strip()
code = list(map(int, re.findall(r"-?\d+", read)))
prog = IntcodeComputer(code)

# -----------------------------
# Helper functions
# -----------------------------
def parseOutput(outputStr):
    lines = outputStr.split("\n")
    things = []
    places = []
    i = 0
    while i < len(lines):
        if lines[i].startswith("Items here:"):
            i += 1
            while i < len(lines) and lines[i].startswith("- "):
                things.append(lines[i][2:])
                i += 1
        elif lines[i].startswith("Doors here lead:"):
            i += 1
            while i < len(lines) and lines[i].startswith("- "):
                places.append(lines[i][2:])
                i += 1
        else:
            i += 1
    return things, places

def tick(inp):
    print("inputting: " + inp)
    inp = [ord(c) for c in inp + "\n"]
    prog.addInputs(inp)
    prog.step()
    output = prog.consumeOutputs()
    outputStr = "".join([chr(c) for c in output])
    print("_" * 100)
    print(outputStr)
    print("_" * 100)
    return outputStr

# -----------------------------
# Main logic
# -----------------------------
def run():
    outputStr = tick("")
    inv = []
    things, places = parseOutput(outputStr)

    # Exploración automática hasta colectar todos los ítems
    while True:
        if "== Pressure-Sensitive Floor ==" in outputStr and len(inv) >= 8:
            break
        # Movimiento aleatorio
        outputStr = tick(random.choice(places))
        things, places = parseOutput(outputStr)
        # Recoger items
        for thing in things:
            if thing in [
                "giant electromagnet",
                "infinite loop",
                "photons",
                "escape pod",
                "molten lava",
            ]:
                continue
            if thing not in inv:
                outputStr = tick("take " + thing)
                inv.append(thing)

    # Intentos de pasar el piso de presión
    floor = []
    for t in range(10**5):
        outputStr = tick("south")  # cambiar según la dirección que conduce al piso
        if "heavier" in outputStr:
            if floor:
                item = random.choice(floor)
                floor.remove(item)
                inv.append(item)
                outputStr = tick("take " + item)
        elif "lighter" in outputStr:
            if inv:
                item = random.choice(inv)
                inv.remove(item)
                floor.append(item)
                outputStr = tick("drop " + item)
        else:
            print("¡Éxito después de intentar", t, "veces!")
            break

    # Modo manual
    while True:
        inp = input("Comando> ")
        outputStr = tick(inp)

# -----------------------------
# Ejecutar
# -----------------------------
run()
