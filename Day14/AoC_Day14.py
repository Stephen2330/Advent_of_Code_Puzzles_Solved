# AoC 2020 - Day 14: Docking Data

with open("input.txt") as f:
    lines = [line.strip() for line in f]

def part1(lines):
    memory = {}
    mask = ""
    for line in lines:
        if line.startswith("mask"):
            mask = line.split(" = ")[1]
        else:
            addr, val = line.split(" = ")
            addr = int(addr[4:-1])
            val = int(val)
            val_bin = list(f"{val:036b}")
            for i, m in enumerate(mask):
                if m != 'X':
                    val_bin[i] = m
            memory[addr] = int("".join(val_bin), 2)
    return sum(memory.values())

def part2(lines):
    memory = {}
    mask = ""
    for line in lines:
        if line.startswith("mask"):
            mask = line.split(" = ")[1]
        else:
            addr, val = line.split(" = ")
            addr = int(addr[4:-1])
            val = int(val)
            addr_bin = list(f"{addr:036b}")
            floating = []
            for i, m in enumerate(mask):
                if m=='1':
                    addr_bin[i]='1'
                elif m=='X':
                    addr_bin[i]='X'
                    floating.append(i)
            def write_addresses(addr_bin, idx=0):
                if idx == len(floating):
                    memory[int("".join(addr_bin),2)] = val
                    return
                addr_bin[floating[idx]]='0'
                write_addresses(addr_bin, idx+1)
                addr_bin[floating[idx]]='1'
                write_addresses(addr_bin, idx+1)
            write_addresses(addr_bin)
    return sum(memory.values())

print("Day 14 - Parte 1:", part1(lines))
print("Day 14 - Parte 2:", part2(lines))
