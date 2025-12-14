# AoC 2020 - Day 9: Encoding Error

PREAMBLE = 25  # Cambiar según tu input

with open("input.txt", "r") as f:
    numbers = [int(line.strip()) for line in f.readlines()]

# Parte 1: encontrar número inválido
def find_invalid(numbers, preamble):
    for i in range(preamble, len(numbers)):
        prev = numbers[i-preamble:i]
        if not any(numbers[i] == x + y for x in prev for y in prev if x != y):
            return numbers[i]
invalid_number = find_invalid(numbers, PREAMBLE)
print("Day 9 - Parte 1:", invalid_number)

# Parte 2: encontrar subarray contigua que sume invalid_number
def find_contiguous(numbers, target):
    for start in range(len(numbers)):
        total = 0
        for end in range(start, len(numbers)):
            total += numbers[end]
            if total == target:
                subseq = numbers[start:end+1]
                return min(subseq) + max(subseq)
            if total > target:
                break
result2 = find_contiguous(numbers, invalid_number)
print("Day 9 - Parte 2:", result2)
