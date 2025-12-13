def solve_day20(target):
    # --- PART 1 ---------------------------------------------------------
    limit = target // 10
    houses = [0] * (limit + 1)

    for elf in range(1, limit + 1):
        for house in range(elf, limit + 1, elf):
            houses[house] += elf * 10

    part1 = next(i for i, v in enumerate(houses) if v >= target)

    # --- PART 2 ---------------------------------------------------------
    limit = target // 11
    houses = [0] * (limit + 1)

    for elf in range(1, limit + 1):
        count = 0
        for house in range(elf, limit + 1, elf):
            houses[house] += elf * 11
            count += 1
            if count == 50:
                break

    part2 = next(i for i, v in enumerate(houses) if v >= target)

    return part1, part2


# Run it:
target = 33100000
p1, p2 = solve_day20(target)
print("Part 1:", p1)
print("Part 2:", p2)
