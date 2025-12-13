# AoC 2015 - Day 3 (Versión final segura)
# Input: un string con '^', 'v', '<', '>' en 'input.txt'

def move(position, direction):
    """Devuelve la nueva posición (x, y) después de moverse"""
    x, y = position
    if direction == '^':
        y += 1
    elif direction == 'v':
        y -= 1
    elif direction == '>':
        x += 1
    elif direction == '<':
        x -= 1
    return (x, y)

# Leer input de manera segura
with open('input.txt', 'r') as f:
    instructions = f.read().strip()  # Elimina saltos de línea y espacios

# ---------- Parte 1 - Solo Santa ----------
position = (0, 0)
visited = set()
visited.add(position)  # La casa inicial recibe un regalo

for direction in instructions:
    position = move(position, direction)
    visited.add(position)

print("Parte 1 - Casas con al menos un regalo:", len(visited))

# ---------- Parte 2 - Santa y Robo-Santa con alternancia segura ----------
# Separar movimientos de cada uno usando slicing
santa_moves = instructions[::2]  # posiciones 0,2,4,...
robo_moves  = instructions[1::2] # posiciones 1,3,5,...

visited = set()
santa = (0, 0)
robo = (0, 0)
visited.add((0,0))  # La casa inicial recibe regalos de ambos

# Procesar movimientos de ambos
for move_s, move_r in zip(santa_moves, robo_moves):
    santa = move(santa, move_s)
    visited.add(santa)
    
    robo = move(robo, move_r)
    visited.add(robo)

# Si Santa tiene un movimiento extra (input impar)
if len(santa_moves) > len(robo_moves):
    santa = move(santa, santa_moves[-1])
    visited.add(santa)

print("Parte 2 - Casas con al menos un regalo (Santa + Robo-Santa):", len(visited))
