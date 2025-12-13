#!/usr/bin/env python3
"""
AoC 2016 - Day 9: Explosives in Cyberspace
"""

from pathlib import Path

INPUT_FILE = "input.txt"

def decompressed_length_v1(s):
    i = 0
    length = 0
    while i < len(s):
        if s[i] == "(":
            j = s.index(")", i)
            A, B = map(int, s[i+1:j].split("x"))
            i = j + 1
            length += A * B
            i += A
        else:
            length += 1
            i += 1
    return length

def decompressed_length_v2(s, i=0, j=None):
    if j is None:
        j = len(s)
    length = 0
    while i < j:
        if s[i] == "(":
            k = s.index(")", i)
            A, B = map(int, s[i+1:k].split("x"))
            sub_len = decompressed_length_v2(s, k+1, k+1+A)
            length += sub_len * B
            i = k + 1 + A
        else:
            length += 1
            i += 1
    return length

def main():
    s = Path(INPUT_FILE).read_text().strip()

    print("Parte 1:", decompressed_length_v1(s))
    print("Parte 2:", decompressed_length_v2(s))

if __name__ == "__main__":
    main()
