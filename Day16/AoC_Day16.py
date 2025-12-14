#!/usr/bin/env python3
"""
Advent of Code 2019 - Day 16
Flawed Frequency Transmission
"""

def fft(signal):
    base = [0, 1, 0, -1]
    n = len(signal)
    out = []
    for i in range(n):
        s = 0
        for j in range(n):
            s += signal[j] * base[((j + 1) // (i + 1)) % 4]
        out.append(abs(s) % 10)
    return out


def main():
    with open("input.txt") as f:
        signal = [int(c) for c in f.read().strip()]

    # Parte 1
    s = signal[:]
    for _ in range(100):
        s = fft(s)
    print("AoC 2019 - Day 16")
    print("Parte 1:", "".join(map(str, s[:8])))

    # Parte 2
    offset = int("".join(map(str, signal[:7])))
    s = (signal * 10000)[offset:]

    for _ in range(100):
        acc = 0
        for i in range(len(s) - 1, -1, -1):
            acc = (acc + s[i]) % 10
            s[i] = acc

    print("Parte 2:", "".join(map(str, s[:8])))


if __name__ == "__main__":
    main()
