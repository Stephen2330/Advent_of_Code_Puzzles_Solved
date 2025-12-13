#!/usr/bin/env python3
from pathlib import Path
import re
import copy

# ============================================================
# Grupo de combate
# ============================================================
class Group:
    def __init__(self, army, units, hp, dmg, dtype, initiative, weak, immune):
        self.army = army
        self.units = units
        self.hp = hp
        self.dmg = dmg
        self.dtype = dtype
        self.initiative = initiative
        self.weak = weak
        self.immune = immune

    @property
    def power(self):
        return self.units * self.dmg

    def damage_to(self, other):
        if self.dtype in other.immune:
            return 0
        dmg = self.power
        if self.dtype in other.weak:
            dmg *= 2
        return dmg

# ============================================================
# Parsing
# ============================================================
def parse():
    armies = {"Immune": [], "Infection": []}
    current = None

    pattern = re.compile(
        r'(\d+) units each with (\d+) hit points '
        r'(?:\((.*?)\) )?'
        r'with an attack that does (\d+) (\w+) damage '
        r'at initiative (\d+)'
    )

    for line in Path("input.txt").read_text().splitlines():
        line = line.strip()
        if not line:
            continue

        if line.endswith(":"):
            current = "Immune" if line.startswith("Immune") else "Infection"
            continue

        m = pattern.match(line)
        units, hp, extra, dmg, dtype, init = m.groups()

        weak = set()
        immune = set()

        if extra:
            for part in extra.split("; "):
                if part.startswith("weak"):
                    weak = set(part.split(" to ")[1].split(", "))
                elif part.startswith("immune"):
                    immune = set(part.split(" to ")[1].split(", "))

        armies[current].append(
            Group(
                current,
                int(units),
                int(hp),
                int(dmg),
                dtype,
                int(init),
                weak,
                immune
            )
        )

    return armies

# ============================================================
# Simulación de combate
# ============================================================
def simulate(original_armies, boost=0):
    armies = copy.deepcopy(original_armies)

    # Aplicar boost
    for g in armies["Immune"]:
        g.dmg += boost

    while armies["Immune"] and armies["Infection"]:
        # --------------------
        # Target selection
        # --------------------
        targets = {}
        chosen = set()

        groups = sorted(
            armies["Immune"] + armies["Infection"],
            key=lambda g: (-g.power, -g.initiative)
        )

        for g in groups:
            enemies = armies["Infection"] if g.army == "Immune" else armies["Immune"]

            candidates = [
                e for e in enemies
                if e not in chosen and g.damage_to(e) > 0
            ]

            if not candidates:
                continue

            target = max(
                candidates,
                key=lambda e: (
                    g.damage_to(e),
                    e.power,
                    e.initiative
                )
            )

            targets[g] = target
            chosen.add(target)

        # --------------------
        # Attacking
        # --------------------
        any_kill = False

        for g in sorted(groups, key=lambda g: -g.initiative):
            if g.units <= 0 or g not in targets:
                continue

            t = targets[g]
            dmg = g.damage_to(t)
            killed = min(t.units, dmg // t.hp)

            if killed > 0:
                any_kill = True

            t.units -= killed

        # Eliminar muertos
        for army in armies:
            armies[army] = [g for g in armies[army] if g.units > 0]

        # --------------------
        # Stalemate detection
        # --------------------
        if not any_kill:
            return None  # combate infinito

    winner = "Immune" if armies["Immune"] else "Infection"
    units = sum(g.units for g in armies[winner])
    return winner, units

# ============================================================
# Main
# ============================================================
armies = parse()

# --------------------
# Parte 1
# --------------------
winner, units = simulate(armies)
print("Parte 1:", units)

# --------------------
# Parte 2
# --------------------
boost = 1
while True:
    result = simulate(armies, boost)
    if result and result[0] == "Immune":
        print("Parte 2:", result[1])
        break
    boost += 1
