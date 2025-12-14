# AoC 2020 - Day 25

with open("input.txt") as f:
    card, door = map(int,f.read().splitlines())

def transform(subject, loops):
    val = 1
    for _ in range(loops):
        val = (val*subject)%20201227
    return val

# Parte 1: encontrar loop size del card
def find_loop(pub):
    val = 1
    loops = 0
    while val != pub:
        val = (val*7)%20201227
        loops += 1
    return loops

card_loop = find_loop(card)
key = transform(door, card_loop)
print("Day 25 - Parte 1:", key)
print("Day 25 - Parte 2: no hay")  # AoC 2020 Day 25 no tiene Parte 2
