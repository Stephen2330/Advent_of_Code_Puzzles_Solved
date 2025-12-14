# AoC 2020 - Day 5: Binary Boarding

# ------------------------------------------------
# Leer input
# ------------------------------------------------
with open("input.txt", "r") as f:
    boarding_passes = [line.strip() for line in f.readlines()]

# ------------------------------------------------
# Función para convertir asiento a ID
# ------------------------------------------------
def seat_id(bp):
    row = int(bp[:7].replace('F','0').replace('B','1'), 2)
    col = int(bp[7:].replace('L','0').replace('R','1'), 2)
    return row * 8 + col

seat_ids = [seat_id(bp) for bp in boarding_passes]

# Parte 1: ID más alto
print("Day 5 - Parte 1:", max(seat_ids))

# Parte 2: encontrar el asiento faltante
all_ids = set(range(min(seat_ids), max(seat_ids)+1))
missing = all_ids - set(seat_ids)
print("Day 5 - Parte 2:", missing.pop())
