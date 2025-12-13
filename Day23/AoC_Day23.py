# ================================
#  AoC 2015 - Day 23: Opening the Turing Lock
# ================================

def run_program(instructions, A_start):
    registers = {"a": A_start, "b": 0}
    pc = 0  # program counter

    while 0 <= pc < len(instructions):
        instr = instructions[pc]
        parts = instr.replace(",", "").split()

        op = parts[0]

        if op == "hlf":
            r = parts[1]
            registers[r] //= 2
            pc += 1

        elif op == "tpl":
            r = parts[1]
            registers[r] *= 3
            pc += 1

        elif op == "inc":
            r = parts[1]
            registers[r] += 1
            pc += 1

        elif op == "jmp":
            offset = int(parts[1])
            pc += offset

        elif op == "jie":
            r = parts[1]
            offset = int(parts[2])
            if registers[r] % 2 == 0:
                pc += offset
            else:
                pc += 1

        elif op == "jio":
            r = parts[1]
            offset = int(parts[2])
            if registers[r] == 1:
                pc += offset
            else:
                pc += 1

        else:
            raise ValueError("Unknown instruction: " + instr)

    return registers


def solve_day23():
    with open("input.txt") as f:
        instructions = [line.strip() for line in f]

    # Part 1: A = 0
    result1 = run_program(instructions, A_start=0)

    # Part 2: A = 1
    result2 = run_program(instructions, A_start=1)

    return result1["b"], result2["b"]


if __name__ == "__main__":
    p1, p2 = solve_day23()
    print("Part 1:", p1)
    print("Part 2:", p2)
