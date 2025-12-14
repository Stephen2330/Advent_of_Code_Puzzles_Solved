# AoC 2020 - Day 23

with open("input.txt") as f:
    cups = [int(c) for c in f.read().strip()]

def play_cups(cups, moves, extend=False):
    if extend:
        max_cup = 1000000
        cups += list(range(max(cups)+1, max_cup+1))
    cups_map = {cups[i]: cups[(i+1)%len(cups)] for i in range(len(cups))}
    current = cups[0]
    max_cup = max(cups_map)
    for _ in range(moves):
        pick = [cups_map[current]]
        pick.append(cups_map[pick[0]])
        pick.append(cups_map[pick[1]])
        cups_map[current] = cups_map[pick[2]]
        dest = current-1 or max_cup
        while dest in pick or dest==0:
            dest = dest-1 or max_cup
        cups_map[pick[2]] = cups_map[dest]
        cups_map[dest] = pick[0]
        current = cups_map[current]
    return cups_map

# Parte 1
cups_map = play_cups(cups, 100)
res = []
c = 1
for _ in range(len(cups)-1):
    c = cups_map[c]
    res.append(str(c))
print("Day 23 - Parte 1:", ''.join(res))

# Parte 2
cups_map2 = play_cups(cups, 10000000, extend=True)
a = cups_map2[1]
b = cups_map2[a]
print("Day 23 - Parte 2:", a*b)
