# AoC 2020 - Day 15: Rambunctious Recitation

with open("input.txt") as f:
    start = [int(x) for x in f.read().strip().split(',')]

def play_game(start, turns):
    last_seen = {num:i+1 for i,num in enumerate(start[:-1])}
    last = start[-1]
    for turn in range(len(start), turns):
        if last in last_seen:
            new = turn - last_seen[last]
        else:
            new = 0
        last_seen[last] = turn
        last = new
    return last

print("Day 15 - Parte 1:", play_game(start, 2020))
print("Day 15 - Parte 2:", play_game(start, 30000000))
