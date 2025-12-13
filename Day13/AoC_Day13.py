import re

# ------------------------
# Leer input
# ------------------------
with open('input.txt') as f:
    lines = [l.rstrip('\n') for l in f]

# ------------------------
# Normalizar vías: reemplazar carritos por las vías correspondientes
# ------------------------
track = [
    l.replace('>', '-').replace('<', '-').replace('^', '|').replace('v', '|')
    for l in lines
]

# ------------------------
# Inicializar carritos
# ------------------------
# Cada carrito: (y, x, dir, turn)  turn=0->izquierda,1->recto,2->derecha
carts = []
for y, l in enumerate(lines):
    for m in re.finditer(r'[<>v\^]', l):
        carts.append([y, m.start(), m.group(0), 0])

# ------------------------
# Simulación
# ------------------------
part1done = False

while True:
    crashed = set()
    carts.sort()  # orden natural: y, x
    for i in range(len(carts)):
        y, x, ch, k = carts[i]
        if (y, x) in crashed:
            continue

        # Movimiento
        if ch == '>':
            n = (y, x + 1)
        elif ch == '<':
            n = (y, x - 1)
        elif ch == '^':
            n = (y - 1, x)
        elif ch == 'v':
            n = (y + 1, x)
        ny, nx = n

        # Colisiones
        if any(c[0] == ny and c[1] == nx for c in carts):
            if not part1done:
                print("Parte 1 - Primera colisión:", nx, ny)
                part1done = True
            crashed.add((ny, nx))

        # Curvas
        if track[ny][nx] in '\\/':
            ch = {
                '>\\': 'v', '<\\': '^', '^\\': '<', 'v\\': '>',
                '>/': '^', '</': 'v', '^/': '>', 'v/': '<'
            }[ch + track[ny][nx]]
        # Intersección
        elif track[ny][nx] == '+':
            ch = {
                '>0': '^', '>1': '>', '>2': 'v',
                '<0': 'v', '<1': '<', '<2': '^',
                '^0': '<', '^1': '^', '^2': '>',
                'v0': '>', 'v1': 'v', 'v2': '<',
            }[ch + str(k)]
            k = (k + 1) % 3

        carts[i] = [ny, nx, ch, k]

    # Eliminar carritos colisionados
    carts = [c for c in carts if (c[0], c[1]) not in crashed]

    # Si queda un carrito, terminar
    if len(carts) == 1:
        print("Parte 2 - Último carrito:", carts[0][1], carts[0][0])
        break
