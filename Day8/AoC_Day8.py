# AoC 2020 - Day 8: Handheld Halting

# ------------------------------------------------
# Leer input
# ------------------------------------------------
with open("input.txt", "r") as f:
    instructions = [line.strip().split() for line in f.readlines()]

# Ejecutar programa, devuelve (terminó correctamente, valor_acc)
def run_program(instr):
    acc = 0
    ptr = 0
    seen = set()
    while ptr < len(instr):
        if ptr in seen:
            return (False, acc)
        seen.add(ptr)
        op, val = instr[ptr]
        val = int(val)
        if op == "acc":
            acc += val
            ptr += 1
        elif op == "jmp":
            ptr += val
        elif op == "nop":
            ptr += 1
    return (True, acc)

# Parte 1
_, acc1 = run_program(instructions)
print("Day 8 - Parte 1:", acc1)

# Parte 2
for i, (op, val) in enumerate(instructions):
    if op in ["nop","jmp"]:
        modified = instructions.copy()
        modified[i] = ("jmp" if op=="nop" else "nop", val)
        terminated, acc2 = run_program(modified)
        if terminated:
            print("Day 8 - Parte 2:", acc2)
            break
