# AoC 2020 - Day 17: Conway Cubes

from itertools import product

with open("input.txt") as f:
    init = [line.strip() for line in f]

def simulate(active, dims=3, cycles=6):
    active_set = set((x,y,0) if dims==3 else (x,y,0,0) 
                     for x,row in enumerate(init) for y,val in enumerate(row) if val=='#')
    for _ in range(cycles):
        new_active = set()
        to_check = set()
        for cell in active_set:
            to_check.add(cell)
            for delta in product([-1,0,1], repeat=dims):
                neighbor = tuple(c+d for c,d in zip(cell, delta))
                to_check.add(neighbor)
        for cell in to_check:
            count = sum(tuple(c+d for c,d in zip(cell, delta)) in active_set 
                        for delta in product([-1,0,1], repeat=dims) if any(delta))
            if cell in active_set and count in [2,3]:
                new_active.add(cell)
            if cell not in active_set and count==3:
                new_active.add(cell)
        active_set = new_active
    return len(active_set)

print("Day 17 - Parte 1:", simulate(init, dims=3))
print("Day 17 - Parte 2:", simulate(init, dims=4))
