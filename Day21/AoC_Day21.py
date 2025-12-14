# AoC 2020 - Day 21

from collections import defaultdict

with open("input.txt") as f:
    foods = [line.strip().split(" (contains ") for line in f]

ingredients_list = []
allergens_map = defaultdict(list)

for ing, al in foods:
    ing_set = set(ing.split())
    ingredients_list.append(ing_set)
    al = al[:-1]  # quitar ')'
    for a in al.split(", "):
        allergens_map[a].append(ing_set)

# posibles ingredientes para cada alergeno
possible = {}
for a, lists in allergens_map.items():
    possible[a] = set.intersection(*lists)

# Parte 1: ingredientes que no son ningún alergeno
all_ingredients = set(i for ing in ingredients_list for i in ing)
dangerous = set.union(*possible.values())
safe_ingredients = all_ingredients - dangerous

count_safe = sum(i in safe_ingredients for ing in ingredients_list for i in ing)
print("Day 21 - Parte 1:", count_safe)

# Parte 2: asignar alergenos a ingredientes
assigned = {}
while possible:
    found = [a for a,s in possible.items() if len(s)==1]
    for a in found:
        ing = possible[a].pop()
        assigned[a] = ing
        possible.pop(a)
        for s in possible.values():
            s.discard(ing)

# lista canónica
canonical = ','.join(assigned[a] for a in sorted(assigned))
print("Day 21 - Parte 2:", canonical)
