#!/usr/bin/env python3
"""
AoC 2016 - Day 4: Security Through Obscurity
Lee 'input.txt' y calcula:
- Parte 1: Suma de sector IDs de habitaciones reales
- Parte 2: Sector ID de la habitación que contiene "northpole"
"""

from pathlib import Path
from collections import Counter

INPUT_FILE = "input.txt"


def parse_line(line):
    # Ejemplo de línea:
    # aaaaa-bbb-z-y-x-123[abxyz]
    name_part, rest = line.rsplit("-", 1)
    sector_str, checksum = rest.split("[")
    checksum = checksum.strip("]")
    sector_id = int(sector_str)
    return name_part, sector_id, checksum


def is_real_room(name, checksum):
    # name con guiones
    letters = name.replace("-", "")
    counts = Counter(letters)

    # Ordenar por frecuencia desc, después alfabéticamente
    ordered = sorted(counts.items(), key=lambda x: (-x[1], x[0]))

    calculated = "".join(letter for letter, _ in ordered[:5])
    return calculated == checksum


def decrypt_name(name, sector_id):
    shift = sector_id % 26
    result = []

    for ch in name:
        if ch == "-":
            result.append(" ")
        else:
            # rotación en alfabeto
            new_char = chr((ord(ch) - ord('a') + shift) % 26 + ord('a'))
            result.append(new_char)

    return "".join(result)


def main():
    path = Path(INPUT_FILE)
    if not path.exists():
        print(f"No se encontró {INPUT_FILE}")
        return

    lines = [line.strip() for line in path.read_text().splitlines() if line.strip()]

    total_sector_sum = 0
    northpole_sector = None

    for line in lines:
        name, sector_id, checksum = parse_line(line)

        if is_real_room(name, checksum):
            # Parte 1
            total_sector_sum += sector_id

            # Parte 2
            decrypted = decrypt_name(name, sector_id)
            if "north" in decrypted and "pole" in decrypted:
                northpole_sector = sector_id

    print("AoC 2016 — Day 4: Security Through Obscurity")
    print("-------------------------------------------")
    print("Parte 1: Suma de sector IDs reales =", total_sector_sum)
    print("Parte 2: Sector ID del 'northpole' =", northpole_sector)


if __name__ == "__main__":
    main()
