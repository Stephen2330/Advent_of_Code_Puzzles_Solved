# AoC 2020 - Day 10: Adapter Array

with open("input.txt", "r") as f:
    adapters = sorted([int(line.strip()) for line in f.readlines()])

# Agregar cargador (0) y dispositivo (max+3)
adapters = [0] + adapters + [max(adapters)+3]

# Parte 1
diffs = [adapters[i+1]-adapters[i] for i in range(len(adapters)-1)]
print("Day 10 - Parte 1:", diffs.count(1) * diffs.count(3))

# Parte 2: DP - cuántas formas de llegar a cada adaptador
ways = {0:1}
for a in adapters[1:]:
    ways[a] = ways.get(a-1,0) + ways.get(a-2,0) + ways.get(a-3,0)
print("Day 10 - Parte 2:", ways[adapters[-1]])
