# AoC 2020 - Day 2: Password Philosophy

# ------------------------------------------------
# Lee el input desde 'input.txt', un línea por contraseña
# ------------------------------------------------
with open("input.txt", "r") as f:
    lines = [line.strip() for line in f.readlines()]

# ------------------------------------------------
# Parte 1: Conteo de letras
# ------------------------------------------------
valid_count_1 = 0
for line in lines:
    policy, letter, password = line.split()
    min_count, max_count = map(int, policy.split('-'))
    letter = letter[0]  # quitar ':'
    
    if min_count <= password.count(letter) <= max_count:
        valid_count_1 += 1

print("Parte 1:")
print(f"Número de contraseñas válidas: {valid_count_1}")

# ------------------------------------------------
# Parte 2: Posiciones
# ------------------------------------------------
valid_count_2 = 0
for line in lines:
    policy, letter, password = line.split()
    pos1, pos2 = map(int, policy.split('-'))
    letter = letter[0]
    
    # las posiciones en Python son 0-indexed
    if (password[pos1-1] == letter) ^ (password[pos2-1] == letter):
        valid_count_2 += 1

print("\nParte 2:")
print(f"Número de contraseñas válidas: {valid_count_2}")
