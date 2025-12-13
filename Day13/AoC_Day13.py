import itertools, re


def parse(input_text):
    rules = {}
    people = set()
    for line in input_text.strip().splitlines():
        m = re.match(
            r"(\w+) would (gain|lose) (\d+) happiness units by sitting next to (\w+).",
            line,
        )
        if not m:
            continue
        p1, sign, amount, p2 = m.groups()
        amount = int(amount) if sign == "gain" else -int(amount)
        rules[(p1, p2)] = amount
        people.add(p1)
        people.add(p2)
    return rules, people


def total_happiness(ordering, rules):
    total = 0
    n = len(ordering)

    for i in range(n):
        a = ordering[i]
        b = ordering[(i + 1) % n]  # Circular
        total += rules.get((a, b), 0)
        total += rules.get((b, a), 0)
    return total

def solve(input_text, include_you=False):
    rules, people = parse(input_text)
    if include_you:
        for p in people:
            rules[("You", p)] = 0
            rules[(p, "You")] = 0
        people.add("You")
    best = float("-inf")
    
    #Fijar a una persona para reducir permutaciones circulares duplicadas
    people_list = list(people)
    fixed = people_list[0]
    remaining = [p for p in people_list if p != fixed]
    for perm in itertools.permutations(remaining):
        ordering = [fixed] + list(perm)
        score = total_happiness(ordering, rules)
        best = max(best, score)
    return best


with open("input.txt") as f:
    data = f.read()

#Part1
print("Part 1: ", solve(data))

#part2
print("Part 2: ", solve(data, include_you=True))
