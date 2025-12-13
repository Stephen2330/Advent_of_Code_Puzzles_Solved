import re

# Datos reales de MFCSAM
MFCSAM = {
    "children": 3,
    "cats": 7,
    "samoyeds": 2,
    "pomeranians": 3,
    "akitas": 0,
    "vizslas": 0,
    "goldfish": 5,
    "trees": 3,
    "cars": 2,
    "perfumes": 1,
}

def parse_line(line):
    # Ejemplo:
    #   Sue 1: goldfish: 9, cars: 0, samoyeds: 9
    m = re.match(r"Sue (\d+): (.*)", line)
    sue_id = int(m.group(1))
    rest = m.group(2).split(", ")
    
    props = {}
    for part in rest:
        k, v = part.split(": ")
        props[k] = int(v)
    
    return sue_id, props


def matches_part1(props):
    """Coincidencia exacta en todos los campos presentes."""
    for k, v in props.items():
        if MFCSAM[k] != v:
            return False
    return True


def matches_part2(props):
    """
    Reglas especiales:
    - cats, trees: Sue tiene MÁS que MFCSAM
    - pomeranians, goldfish: Sue tiene MENOS que MFCSAM
    - resto: coincidencia exacta
    """
    for k, v in props.items():
        if k in ("cats", "trees"):
            if v <= MFCSAM[k]:
                return False
        elif k in ("pomeranians", "goldfish"):
            if v >= MFCSAM[k]:
                return False
        else:
            if MFCSAM[k] != v:
                return False
    return True


# -------------------------------
#   LECTURA DE INPUT
# -------------------------------
with open("input.txt") as f:
    lines = [line.strip() for line in f]

sues = [parse_line(line) for line in lines]

# PART 1
for sue_id, props in sues:
    if matches_part1(props):
        print("Parte 1 – Sue correcta:", sue_id)
        break

# PART 2
for sue_id, props in sues:
    if matches_part2(props):
        print("Parte 2 – Sue correcta:", sue_id)
        break
