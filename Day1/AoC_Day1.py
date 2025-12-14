# AoC 2020 - Day 1: Report Repair

# ------------------------------------------------
# Lee tu input desde un archivo 'input.txt', un número por línea
# ------------------------------------------------
with open("input.txt", "r") as f:
    numbers = [int(line.strip()) for line in f.readlines()]

# ------------------------------------------------
# Parte 1: Encuentra dos números que sumen 2020
# ------------------------------------------------
found = False
for i in range(len(numbers)):
    for j in range(i+1, len(numbers)):
        if numbers[i] + numbers[j] == 2020:
            print("Parte 1:")
            print(f"Números: {numbers[i]} y {numbers[j]}")
            print(f"Multiplicación: {numbers[i] * numbers[j]}")
            found = True
            break
    if found:
        break

# ------------------------------------------------
# Parte 2: Encuentra tres números que sumen 2020
# ------------------------------------------------
found = False
for i in range(len(numbers)):
    for j in range(i+1, len(numbers)):
        for k in range(j+1, len(numbers)):
            if numbers[i] + numbers[j] + numbers[k] == 2020:
                print("\nParte 2:")
                print(f"Números: {numbers[i]}, {numbers[j]} y {numbers[k]}")
                print(f"Multiplicación: {numbers[i] * numbers[j] * numbers[k]}")
                found = True
                break
        if found:
            break
    if found:
        break
