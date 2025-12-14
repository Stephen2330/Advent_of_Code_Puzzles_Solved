#!/usr/bin/env python3
"""
Advent of Code 2019 - Day 22
Slam Shuffle
Solución completa: Parte 1 y Parte 2
"""

# ---------------- Helpers ----------------

def parse_instructions(filename):
    with open(filename) as f:
        return [line.strip() for line in f]

# ---------------- Part 1 ----------------

def part1(instructions, deck_size=10007, card=2019):
    deck = list(range(deck_size))
    for instr in instructions:
        if instr.startswith("deal into new stack"):
            deck.reverse()
        elif instr.startswith("cut"):
            n = int(instr.split()[-1])
            deck = deck[n:] + deck[:n]
        elif instr.startswith("deal with increment"):
            n = int(instr.split()[-1])
            new_deck = [0] * deck_size
            pos = 0
            for c in deck:
                new_deck[pos] = c
                pos = (pos + n) % deck_size
            deck = new_deck
    return deck.index(card)

# ---------------- Part 2 (modular arithmetic) ----------------

def modinv(a, m):
    """Inversa modular usando pow (algoritmo extendido de Euclides)"""
    return pow(a, -1, m)

def part2(instructions, deck_size=119315717514047, repeats=101741582076661, position=2020):
    """
    Calcula la carta que estará en la posición `position` después de aplicar
    las instrucciones `repeats` veces sobre una baraja enorme usando
    aritmética modular y función lineal inversa.
    """
    a, b = 1, 0  # Función lineal f(x) = a*x + b mod deck_size

    # Procesar instrucciones en orden inverso (porque queremos la función inversa)
    for instr in reversed(instructions):
        if instr.startswith("deal into new stack"):
            a, b = (-a) % deck_size, (-b - 1) % deck_size
        elif instr.startswith("cut"):
            n = int(instr.split()[-1])
            b = (b + n) % deck_size
        elif instr.startswith("deal with increment"):
            n = int(instr.split()[-1])
            inv = modinv(n, deck_size)
            a, b = (a * inv) % deck_size, (b * inv) % deck_size

    # Aplicar la función repetida veces usando fórmula para serie geométrica modular
    a_n = pow(a, repeats, deck_size)
    b_n = b * (1 - a_n) * modinv((1 - a) % deck_size, deck_size) % deck_size

    return (a_n * position + b_n) % deck_size

# ---------------- Main ----------------

def main():
    instructions = parse_instructions("input.txt")

    # Parte 1
    res1 = part1(instructions)
    print("AoC 2019 - Day 22")
    print("Parte 1:", res1)

    # Parte 2
    res2 = part2(instructions)
    print("Parte 2:", res2)

if __name__ == "__main__":
    main()
