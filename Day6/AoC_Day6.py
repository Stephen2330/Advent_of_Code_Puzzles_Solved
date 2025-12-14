# AoC 2020 - Day 6: Custom Customs

with open("input.txt", "r") as f:
    content = f.read().strip()

groups = [g.splitlines() for g in content.split("\n\n")]

# Parte 1: letras únicas por grupo
def part1(groups):
    return sum(len(set("".join(g))) for g in groups)

# Parte 2: letras comunes en todos los miembros
def part2(groups):
    total = 0
    for g in groups:
        common = set(g[0])
        for person in g[1:]:
            common &= set(person)
        total += len(common)
    return total

print("Day 6 - Parte 1:", part1(groups))
print("Day 6 - Parte 2:", part2(groups))
