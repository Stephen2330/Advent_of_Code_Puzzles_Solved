#!/usr/bin/env python3
"""
Advent of Code 2019 - Day 8
Space Image Format
Solución completa: Parte 1 y Parte 2
"""

INPUT_FILE = "input.txt"
WIDTH = 25
HEIGHT = 6
LAYER_SIZE = WIDTH * HEIGHT


def main():
    with open(INPUT_FILE) as f:
        data = f.read().strip()

    layers = [
        data[i:i + LAYER_SIZE]
        for i in range(0, len(data), LAYER_SIZE)
    ]

    # ---------- Parte 1 ----------
    best_layer = min(layers, key=lambda l: l.count("0"))
    part1 = best_layer.count("1") * best_layer.count("2")

    print("AoC 2019 - Day 8")
    print("Parte 1:", part1)

    # ---------- Parte 2 ----------
    final_image = ["2"] * LAYER_SIZE

    for layer in layers:
        for i, pixel in enumerate(layer):
            if final_image[i] == "2" and pixel != "2":
                final_image[i] = pixel

    print("Parte 2:")
    for y in range(HEIGHT):
        row = final_image[y * WIDTH:(y + 1) * WIDTH]
        print("".join("█" if p == "1" else " " for p in row))


if __name__ == "__main__":
    main()
