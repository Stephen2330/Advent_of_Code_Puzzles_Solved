#!/usr/bin/env python3
from pathlib import Path

# ------------------------
# Leer input
# ------------------------
target = int(Path("input.txt").read_text().strip())
recipes = [3, 7]
elf1, elf2 = 0, 1

# ------------------------
# Parte 1
# ------------------------
while len(recipes) < target + 10:
    new_recipe = recipes[elf1] + recipes[elf2]
    if new_recipe >= 10:
        recipes.append(new_recipe // 10)
    recipes.append(new_recipe % 10)
    elf1 = (elf1 + recipes[elf1] + 1) % len(recipes)
    elf2 = (elf2 + recipes[elf2] + 1) % len(recipes)

print("Día 14 - Parte 1:", ''.join(map(str, recipes[target:target + 10])))

# ------------------------
# Parte 2
# ------------------------
target_str = str(target)
target_len = len(target_str)
recipes = [3, 7]
elf1, elf2 = 0, 1

found = False
while not found:
    new_recipe = recipes[elf1] + recipes[elf2]
    digits = [new_recipe // 10] if new_recipe >= 10 else []
    digits.append(new_recipe % 10)
    for d in digits:
        recipes.append(d)
        # Comprobar si aparece la secuencia al final
        if ''.join(map(str, recipes[-target_len:])) == target_str:
            found = True
            break
        if ''.join(map(str, recipes[-target_len-1:-1])) == target_str:
            found = True
            recipes.pop()  # Ajustar el índice correcto
            break
    elf1 = (elf1 + recipes[elf1] + 1) % len(recipes)
    elf2 = (elf2 + recipes[elf2] + 1) % len(recipes)

print("Día 14 - Parte 2:", len(recipes) - target_len)
