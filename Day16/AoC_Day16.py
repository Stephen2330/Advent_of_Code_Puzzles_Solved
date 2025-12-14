# AoC 2020 - Day 16: Ticket Translation

import re
from collections import defaultdict

with open("input.txt") as f:
    rules_raw, my_ticket_raw, nearby_raw = f.read().split("\n\n")
    
rules = {}
for line in rules_raw.splitlines():
    name, rest = line.split(": ")
    ranges = [tuple(map(int, r.split("-"))) for r in rest.split(" or ")]
    rules[name] = ranges

my_ticket = [int(x) for x in my_ticket_raw.splitlines()[1].split(',')]
nearby_tickets = [[int(x) for x in line.split(',')] for line in nearby_raw.splitlines()[1:]]

# Parte 1
def invalid_values(ticket):
    vals = []
    for num in ticket:
        if not any(r[0]<=num<=r[1] for ranges in rules.values() for r in ranges):
            vals.append(num)
    return vals

print("Day 16 - Parte 1:", sum(sum(invalid_values(t)) for t in nearby_tickets))

# Filtrar tickets válidos
valid_tickets = [t for t in nearby_tickets if not invalid_values(t)]

# Parte 2: deducir columnas
possible = defaultdict(set)
for i in range(len(my_ticket)):
    for field, ranges in rules.items():
        if all(any(r[0]<=t[i]<=r[1] for r in ranges) for t in valid_tickets):
            possible[i].add(field)

# asignación única
assigned = {}
while possible:
    for i, fields in list(possible.items()):
        if len(fields) == 1:
            field = fields.pop()
            assigned[i] = field
            del possible[i]
            for s in possible.values():
                s.discard(field)

res = 1
for i, field in assigned.items():
    if field.startswith("departure"):
        res *= my_ticket[i]

print("Day 16 - Parte 2:", res)
