# AoC 2020 - Day 19: Monster Messages

import re

with open("input.txt") as f:
    rules_raw, messages_raw = f.read().split("\n\n")

rules = {}
for line in rules_raw.splitlines():
    n, r = line.split(": ")
    rules[int(n)] = r.replace('"','')

messages = messages_raw.splitlines()

def build_regex(n, part2=False, cache=None):
    if cache is None:
        cache = {}
    if part2 and n==8:
        return f"({build_regex(42, part2, cache)})+"
    if part2 and n==11:
        r42, r31 = build_regex(42, part2, cache), build_regex(31, part2, cache)
        return '(' + '|'.join(f'{r42}{{{i}}}{r31}{{{i}}}' for i in range(1,6)) + ')'
    if n in cache:
        return cache[n]
    r = rules[n]
    if r in ['a','b']:
        cache[n] = r
        return r
    parts = []
    for option in r.split(" | "):
        sub = ''.join(build_regex(int(x), part2, cache) for x in option.split())
        parts.append(sub)
    regex = '(' + '|'.join(parts) + ')'
    cache[n] = regex
    return regex



pattern1 = re.compile("^"+build_regex(0)+"$")
pattern2 = re.compile("^"+build_regex(0, part2=True)+"$")

print("Day 19 - Parte 1:", sum(bool(pattern1.fullmatch(m)) for m in messages))
print("Day 19 - Parte 2:", sum(bool(pattern2.fullmatch(m)) for m in messages))
