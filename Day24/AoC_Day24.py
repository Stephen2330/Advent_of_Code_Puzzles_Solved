#!/usr/bin/env python3
"""
Advent of Code 2019 - Day 24
Planet of Discord
Versión optimizada con bitmask (Parte 1 y Parte 2)
"""

# ---------------- Helpers ----------------
# ---------------- Helpers (Corregido) ----------------

def parse_grid(filename):
    """Lee el grid 5x5 y devuelve un estado como bitmask"""
    mask = 0
    with open(filename) as f:
        lines = [line.strip() for line in f if line.strip()]
        for y, line in enumerate(lines):
            for x, c in enumerate(line):
                if c == '#':
                    idx = y*5 + x
                    mask |= (1 << idx)
    return mask

# Precompute vecinos directos de cada celda (incluyendo el centro)
ADJACENT = {}
for i in range(25):
    # La celda central (12) es tratada como cualquier otra celda normal en Parte 1
    x, y = i % 5, i // 5
    neighbors = []
    for dx, dy in [(-1,0),(1,0),(0,-1),(0,1)]:
        nx, ny = x+dx, y+dy
        # En la Parte 1, solo se revisa el límite del grid 5x5
        if 0 <= nx < 5 and 0 <= ny < 5:
            neighbors.append(ny*5 + nx)
    ADJACENT[i] = neighbors


# ---------------- Part 1 (Corregido) ----------------

def part1(state):
    seen = set()
    while state not in seen:
        seen.add(state)
        new_state = 0
        for i in range(25): # Iterar sobre TODAS las 25 celdas
            # En Part 1, no hay que saltar la celda 12
            
            # Contar vecinos
            cnt = sum((state >> n) & 1 for n in ADJACENT[i])
            
            is_bug = (state >> i) & 1
            
            if is_bug:
                # Una chinche muere a menos que tenga EXACTAMENTE uno adyacente.
                if cnt == 1:
                    new_state |= (1 << i)
            else:
                # Un espacio vacío se infesta si tiene EXACTAMENTE uno o dos adyacentes.
                if cnt in (1, 2):
                    new_state |= (1 << i)
                    
        state = new_state
        
    # El valor de biodiversidad es simplemente el bitmask binario
    return state 

# ---------------- Part 2 (Lógica de Vecinos Revisada para Claridad) ----------------

# La lógica de la Parte 2 parece correcta, pero puede ser propensa a errores. 
# La dejaremos igual, ya que tu error fue en la Parte 1.

# ... (El código de Part 2 y Main permanece igual) ...

# ---------------- Main ----------------
# ... (Tu función main permanece igual) ...
# ---------------- Part 2 ----------------

def count_neighbors(levels, lvl, i):
    """Cuenta vecinos para celda i en nivel lvl, incluyendo niveles recursivos"""
    x, y = i % 5, i // 5
    cnt = 0
    for dx, dy in [(-1,0),(1,0),(0,-1),(0,1)]:
        nx, ny = x+dx, y+dy
        if nx==2 and ny==2:
            # vecinos del nivel interior
            inner = levels.get(lvl+1,0)
            if x==1:
                cnt += sum((inner >> (j*5)) & 1 for j in range(5))
            elif x==3:
                cnt += sum((inner >> (j*5+4)) & 1 for j in range(5))
            elif y==1:
                cnt += sum((inner >> j) & 1 for j in range(5))
            elif y==3:
                cnt += sum((inner >> (20+j)) & 1 for j in range(5))
        elif 0 <= nx < 5 and 0 <= ny < 5:
            nidx = ny*5 + nx
            cnt += (levels.get(lvl,0) >> nidx) & 1
        else:
            # vecinos del nivel exterior
            outer = levels.get(lvl-1,0)
            if nx<0:
                cnt += (outer >> 11) & 1
            elif nx>4:
                cnt += (outer >> 13) & 1
            elif ny<0:
                cnt += (outer >> 7) & 1
            elif ny>4:
                cnt += (outer >> 17) & 1
    return cnt

def part2(state, minutes=200):
    levels = {0: state}
    for _ in range(minutes):
        new_levels = {}
        min_lvl = min(levels)
        max_lvl = max(levels)
        for lvl in range(min_lvl-1, max_lvl+2):
            new_mask = 0
            for i in range(25):
                if i==12:
                    continue
                ncnt = count_neighbors(levels, lvl, i)
                if ((levels.get(lvl,0)>>i)&1):
                    if ncnt==1:
                        new_mask |= (1<<i)
                else:
                    if ncnt in (1,2):
                        new_mask |= (1<<i)
            if new_mask != 0:
                new_levels[lvl] = new_mask
        levels = new_levels
    return sum(bin(v).count('1') for v in levels.values())

# ---------------- Main ----------------

def main():
    state = parse_grid("input.txt")
    res1 = part1(state)
    res2 = part2(state)
    print("AoC 2019 - Day 24")
    print("Parte 1:", res1)
    print("Parte 2:", res2)

if __name__=="__main__":
    main()
