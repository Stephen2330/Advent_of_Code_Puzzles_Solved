from itertools import combinations

with open("input.txt") as f:
    containers = [int(line.strip()) for line in f]
    
TARGET = 150
count_part1 = 0

#Parte 1. Cuantas comb suman 150
for r in range(1, len(containers) + 1):
    for combo in combinations(containers, r):
        if sum(combo) == TARGET:
            count_part1 += 1
            
print("Parte 1 -  Total combinaciones: ", count_part1)

#Parte 2. Combinaciones con menor cantidad contenedores
valid = []
for r in range(1, len(containers) + 1):
    found_level = []
    for combo in combinations(containers, r):
        if sum(combo) == TARGET:
            found_level.append(combo)
            
    if found_level:
        #r es cant min contenedores
        print("Parte 2 - Cantidad mínima contenedores: ", r)
        print("Parte 2 - Numero de combinaciones con ese mínimo: ", len(found_level))
        break
    
    