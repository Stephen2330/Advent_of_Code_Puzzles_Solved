# AoC 2020 - Day 11: Seating System

from copy import deepcopy

with open("input.txt", "r") as f:
    grid = [list(line.strip()) for line in f.readlines()]

directions = [(-1,-1),(-1,0),(-1,1),(0,-1),(0,1),(1,-1),(1,0),(1,1)]

def simulate(grid, part2=False):
    rows, cols = len(grid), len(grid[0])
    changed = True
    g = deepcopy(grid)
    
    def count_occupied(r, c):
        count = 0
        for dr, dc in directions:
            nr, nc = r+dr, c+dc
            while 0 <= nr < rows and 0 <= nc < cols:
                if g[nr][nc] == '#':
                    count += 1
                    break
                elif g[nr][nc] == 'L':
                    break
                if not part2:
                    break
                nr += dr
                nc += dc
        return count
    
    while changed:
        changed = False
        new_g = deepcopy(g)
        for r in range(rows):
            for c in range(cols):
                if g[r][c] == 'L' and count_occupied(r,c) == 0:
                    new_g[r][c] = '#'
                    changed = True
                elif g[r][c] == '#' and count_occupied(r,c) >= (5 if part2 else 4):
                    new_g[r][c] = 'L'
                    changed = True
        g = new_g
    return sum(row.count('#') for row in g)

print("Day 11 - Parte 1:", simulate(grid))
print("Day 11 - Parte 2:", simulate(grid, part2=True))
