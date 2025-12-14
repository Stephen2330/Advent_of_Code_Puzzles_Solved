# AoC 2020 - Day 18: Operation Order

import re

with open("input.txt") as f:
    lines = [line.strip() for line in f]

def eval_expr(expr):
    while '(' in expr:
        expr = re.sub(r'\([^\(\)]+\)', lambda m: str(eval_expr(m.group()[1:-1])), expr)
    tokens = expr.split()
    res = int(tokens[0])
    i = 1
    while i < len(tokens):
        op, val = tokens[i], int(tokens[i+1])
        res = res + val if op=='+' else res*val
        i += 2
    return res

def eval_expr2(expr):
    while '(' in expr:
        expr = re.sub(r'\([^\(\)]+\)', lambda m: str(eval_expr2(m.group()[1:-1])), expr)
    while '+' in expr:
        expr = re.sub(r'(\d+) \+ (\d+)', lambda m: str(int(m.group(1))+int(m.group(2))), expr, count=1)
    parts = map(int, expr.split(' * '))
    return eval('*'.join(map(str, parts)))

print("Day 18 - Parte 1:", sum(eval_expr(l) for l in lines))
print("Day 18 - Parte 2:", sum(eval_expr2(l) for l in lines))
