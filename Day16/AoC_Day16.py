#!/usr/bin/env python3
# day16.py
from pathlib import Path

moves = Path("input.txt").read_text().strip().split(',')

def dance(programs, moves):
    p = programs[:]
    for m in moves:
        if m[0]=='s':
            x = int(m[1:])
            p = p[-x:] + p[:-x]
        elif m[0]=='x':
            a,b = map(int,m[1:].split('/'))
            p[a],p[b] = p[b],p[a]
        else:
            a,b = m[1:].split('/')
            ai,bi = p.index(a), p.index(b)
            p[ai],p[bi] = p[bi],p[ai]
    return p

start = list('abcdefghijklmnop')
p1 = dance(start, moves)
print("Parte 1:", ''.join(p1))

seen = {}
p = start[:]
i = 0
while True:
    s = ''.join(p)
    if s in seen:
        cycle = i - seen[s]
        target = 1_000_000_000
        remaining = (target - seen[s]) % cycle
        # fast forward
        for _ in range(remaining):
            p = dance(p, moves)
        print("Parte 2:", ''.join(p))
        break
    seen[s] = i
    i += 1
    p = dance(p, moves)
