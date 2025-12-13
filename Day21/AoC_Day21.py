#!/usr/bin/env python3

def solve():
    seen = set()
    last = None

    r4 = 0
    first = True

    while True:
        r3 = r4 | 65536
        r4 = 10362650  # constante correcta para tu input

        while True:
            r4 = r4 + (r3 & 255)
            r4 &= 0xFFFFFF
            r4 *= 65899
            r4 &= 0xFFFFFF

            if r3 < 256:
                break
            r3 >>= 8

        # Parte 1: primer valor comparado con r0
        if first:
            print("Parte 1:", r4)
            first = False

        # 👇 CLAVE: detectar repetición ANTES de sobrescribir last
        if r4 in seen:
            print("Parte 2:", last)
            return

        seen.add(r4)
        last = r4


solve()
