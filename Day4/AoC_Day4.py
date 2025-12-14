#!/usr/bin/env python3
"""
Advent of Code 2019 - Day 4
Secure Container
Solución completa: Parte 1 y Parte 2
"""

START = 193651
END = 649729


def is_valid_part1(n):
    s = str(n)

    # Regla: dígitos no decrecientes
    if list(s) != sorted(s):
        return False

    # Regla: al menos un par adyacente
    for i in range(len(s) - 1):
        if s[i] == s[i + 1]:
            return True

    return False


def is_valid_part2(n):
    s = str(n)

    # Regla: dígitos no decrecientes
    if list(s) != sorted(s):
        return False

    # Contar grupos de dígitos
    counts = {}
    i = 0
    while i < len(s):
        j = i
        while j < len(s) and s[j] == s[i]:
            j += 1
        counts[s[i]] = j - i
        i = j

    # Al menos un grupo de exactamente 2
    return 2 in counts.values()


def main():
    count1 = 0
    count2 = 0

    for n in range(START, END + 1):
        if is_valid_part1(n):
            count1 += 1
        if is_valid_part2(n):
            count2 += 1

    print("AoC 2019 - Day 4")
    print(f"Parte 1: {count1}")
    print(f"Parte 2: {count2}")


if __name__ == "__main__":
    main()
