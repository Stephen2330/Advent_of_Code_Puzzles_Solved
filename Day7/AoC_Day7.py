# AoC 2020 - Day 7: Handy Haversacks

from collections import defaultdict

# ------------------------------------------------
# Leer input
# ------------------------------------------------
with open("input.txt", "r") as f:
    rules_raw = [line.strip() for line in f.readlines()]

# ------------------------------------------------
# Parseo de reglas
# ------------------------------------------------
contains = defaultdict(list)  # bolsa -> [(cantidad, bolsa hija)]
contained_in = defaultdict(list)  # bolsa -> bolsas que la contienen

for line in rules_raw:
    bag, rest = line.split(" bags contain ")
    for part in rest.split(", "):
        if part == "no other bags.":
            continue
        count, adj, color, _ = part.split()
        child = f"{adj} {color}"
        contains[bag].append((int(count), child))
        contained_in[child].append(bag)

# Parte 1: cuántas bolsas pueden contener "shiny gold"
def bags_that_can_contain(target):
    result = set()
    stack = contained_in[target]
    while stack:
        b = stack.pop()
        if b not in result:
            result.add(b)
            stack.extend(contained_in[b])
    return result

# Parte 2: cuántas bolsas dentro de "shiny gold"
def count_inside(bag):
    return sum(count * (1 + count_inside(child)) for count, child in contains[bag])

print("Day 7 - Parte 1:", len(bags_that_can_contain("shiny gold")))
print("Day 7 - Parte 2:", count_inside("shiny gold"))
