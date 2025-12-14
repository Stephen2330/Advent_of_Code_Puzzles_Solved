#!/usr/bin/env python3
"""
Advent of Code 2019 - Day 2
1202 Program Alarm
Solución completa: Parte 1 y Parte 2
"""

INPUT_FILE = "input.txt"
TARGET = 19690720


def run_intcode(program):
    """
    Ejecuta un programa Intcode (solo opcodes 1, 2 y 99)
    y retorna la memoria final.
    """
    mem = program[:]   # copia segura
    ip = 0             # instruction pointer

    while True:
        opcode = mem[ip]

        if opcode == 99:
            break

        if opcode not in (1, 2):
            raise ValueError(f"Opcode inválido {opcode} en posición {ip}")

        a_pos = mem[ip + 1]
        b_pos = mem[ip + 2]
        out_pos = mem[ip + 3]

        if opcode == 1:
            mem[out_pos] = mem[a_pos] + mem[b_pos]
        else:  # opcode == 2
            mem[out_pos] = mem[a_pos] * mem[b_pos]

        ip += 4

    return mem


def main():
    # ---------- Leer input ----------
    with open(INPUT_FILE) as f:
        program = [int(x) for x in f.read().replace("\n", "").split(",")]

    # ---------- Parte 1 ----------
    memory = program[:]
    memory[1] = 12
    memory[2] = 2

    result_part1 = run_intcode(memory)[0]
    print("AoC 2019 - Day 2")
    print(f"Parte 1: {result_part1}")

    # ---------- Parte 2 ----------
    for noun in range(100):
        for verb in range(100):
            memory = program[:]
            memory[1] = noun
            memory[2] = verb

            try:
                if run_intcode(memory)[0] == TARGET:
                    answer = 100 * noun + verb
                    print(f"Parte 2: {answer} (noun={noun}, verb={verb})")
                    return
            except ValueError:
                continue


if __name__ == "__main__":
    main()
