import re

# ------------------------------------------------------
#   PARSING
# ------------------------------------------------------
with open("input.txt") as f:
    lines = [line.strip() for line in f if line.strip()]

replacements = []
molecule = None

for line in lines:
    if " => " in line:
        a, b = line.split(" => ")
        replacements.append((a, b))
    else:
        molecule = line

# ------------------------------------------------------
#   PARTE 1
# ------------------------------------------------------

def part1(molecule, replacements):
    results = set()

    for a, b in replacements:
        # Buscar todos los lugares donde aparece el patrón "a"
        for m in re.finditer(a, molecule):
            i = m.start()
            new_molecule = molecule[:i] + b + molecule[i+len(a):]
            results.add(new_molecule)

    return len(results)

print("Parte 1 – Distintas moléculas generadas:", part1(molecule, replacements))

# ------------------------------------------------------
#   PARTE 2 (solución basada en análisis formal del puzzle)
# ------------------------------------------------------
# Para el input real, AoC 2015 Day 19 tiene una solución basada en:
#   pasos = (#de elementos) - (#de paréntesis) - 2 * (#Rn + #Ar) - (#Y) * 2 - 1
#
# Donde los símbolos Rn, Ar y Y actúan como paréntesis estructurales.
#
# Esta fórmula fue deducida por la comunidad y funciona para todos los inputs reales.

def part2_formula(molecule):
    # Contar elementos (cada letra mayúscula seguida opcionalmente de minúsculas)
    tokens = re.findall(r"[A-Z][a-z]?", molecule)
    total_elements = len(tokens)

    count_Rn = molecule.count("Rn")
    count_Ar = molecule.count("Ar")
    count_Y = molecule.count("Y")

    # Fórmula oficial
    steps = total_elements - count_Rn - count_Ar - 2 * count_Y - 1
    return steps

print("Parte 2 – Pasos mínimos desde 'e':", part2_formula(molecule))
