# AoC 2020 - Day 22

from collections import deque

with open("input.txt") as f:
    p1_raw, p2_raw = f.read().split("\n\n")
    p1 = deque(int(x) for x in p1_raw.splitlines()[1:])
    p2 = deque(int(x) for x in p2_raw.splitlines()[1:])

def play(deck1, deck2, recursive=False):
    seen = set()
    while deck1 and deck2:
        if recursive:
            state = (tuple(deck1), tuple(deck2))
            if state in seen:
                return 1, deck1
            seen.add(state)
        c1 = deck1.popleft()
        c2 = deck2.popleft()
        if recursive and len(deck1)>=c1 and len(deck2)>=c2:
            winner, _ = play(deque(list(deck1)[:c1]), deque(list(deck2)[:c2]), recursive=True)
        else:
            winner = 1 if c1>c2 else 2
        if winner==1:
            deck1.extend([c1,c2])
        else:
            deck2.extend([c2,c1])
    return (1, deck1) if deck1 else (2, deck2)

_, winner_deck = play(p1.copy(), p2.copy(), recursive=False)
score = sum((i+1)*card for i, card in enumerate(reversed(winner_deck)))
print("Day 22 - Parte 1:", score)

_, winner_deck2 = play(p1.copy(), p2.copy(), recursive=True)
score2 = sum((i+1)*card for i, card in enumerate(reversed(winner_deck2)))
print("Day 22 - Parte 2:", score2)
