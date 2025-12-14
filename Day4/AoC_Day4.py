# AoC 2020 - Day 4: Passport Processing

import re

# ------------------------------------------------
# Lee los pasaportes desde 'input.txt'
# Cada pasaporte está separado por una línea en blanco
# ------------------------------------------------
with open("input.txt", "r") as f:
    content = f.read().strip()

passports_raw = content.split("\n\n")  # separa por líneas en blanco

# Convierte cada pasaporte en un diccionario de campos
def parse_passport(block):
    fields = block.replace("\n", " ").split()
    passport = {}
    for field in fields:
        key, value = field.split(":")
        passport[key] = value
    return passport

passports = [parse_passport(p) for p in passports_raw]

# ------------------------------------------------
# Funciones de validación
# ------------------------------------------------
required_fields = set(["byr","iyr","eyr","hgt","hcl","ecl","pid"])

def is_valid_part1(passport):
    return required_fields.issubset(passport.keys())

def is_valid_part2(passport):
    if not is_valid_part1(passport):
        return False
    try:
        byr = 1920 <= int(passport["byr"]) <= 2002
        iyr = 2010 <= int(passport["iyr"]) <= 2020
        eyr = 2020 <= int(passport["eyr"]) <= 2030
        hgt_match = re.match(r"^(\d+)(cm|in)$", passport["hgt"])
        if not hgt_match:
            return False
        hgt_val, hgt_unit = int(hgt_match.group(1)), hgt_match.group(2)
        hgt = (150 <= hgt_val <= 193 if hgt_unit=="cm" else 59 <= hgt_val <= 76)
        hcl = re.match(r"^#[0-9a-f]{6}$", passport["hcl"]) is not None
        ecl = passport["ecl"] in ["amb","blu","brn","gry","grn","hzl","oth"]
        pid = re.match(r"^\d{9}$", passport["pid"]) is not None
        return byr and iyr and eyr and hgt and hcl and ecl and pid
    except:
        return False

# ------------------------------------------------
# Conteo de pasaportes válidos
# ------------------------------------------------
valid1 = sum(is_valid_part1(p) for p in passports)
valid2 = sum(is_valid_part2(p) for p in passports)

print("Parte 1:")
print(f"Pasaportes válidos: {valid1}")

print("\nParte 2:")
print(f"Pasaportes válidos: {valid2}")
