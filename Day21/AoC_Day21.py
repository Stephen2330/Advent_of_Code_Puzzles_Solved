import itertools
import re

# ----------------------------------------------------------
# Parse boss stats from input.txt (ya lo tienes leído)
# ----------------------------------------------------------
def parse_boss(input_text):
    hp = dmg = armor = None
    for line in input_text.strip().splitlines():
        if line.startswith("Hit Points:"):
            hp = int(line.split(":")[1])
        elif line.startswith("Damage:"):
            dmg = int(line.split(":")[1])
        elif line.startswith("Armor:"):
            armor = int(line.split(":")[1])
    return hp, dmg, armor


# ----------------------------------------------------------
# Tienda oficial del problema
# ----------------------------------------------------------

weapons = [
    ("Dagger",     8, 4, 0),
    ("Shortsword", 10, 5, 0),
    ("Warhammer",  25, 6, 0),
    ("Longsword",  40, 7, 0),
    ("Greataxe",   74, 8, 0),
]

armor = [
    ("None",       0, 0, 0),
    ("Leather",   13, 0, 1),
    ("Chainmail", 31, 0, 2),
    ("Splintmail",53, 0, 3),
    ("Bandedmail",75, 0, 4),
    ("Platemail",102,0, 5),
]

rings = [
    ("Dmg+1", 25, 1, 0),
    ("Dmg+2", 50, 2, 0),
    ("Dmg+3",100, 3, 0),
    ("Def+1", 20, 0, 1),
    ("Def+2", 40, 0, 2),
    ("Def+3", 80, 0, 3),
]

# ----------------------------------------------------------
# Simulación del combate
# ----------------------------------------------------------
def does_player_win(player_hp, player_dmg, player_armor, boss_hp, boss_dmg, boss_armor):
    # Daño efectivo por turno
    p_hit = max(1, player_dmg - boss_armor)
    b_hit = max(1, boss_dmg - player_armor)

    # Turnos necesarios para matar
    turns_to_kill_boss = (boss_hp + p_hit - 1) // p_hit
    turns_to_kill_player = (player_hp + b_hit - 1) // b_hit

    return turns_to_kill_boss <= turns_to_kill_player


# ----------------------------------------------------------
# Resolver Part 1 y Part 2
# ----------------------------------------------------------
def solve(input_text):
    boss_hp, boss_dmg, boss_armor = parse_boss(input_text)

    min_cost_win = float("inf")
    max_cost_lose = 0

    # Todas las combinaciones: 1 weapon, 1 armor (incluyendo None), 0-2 rings
    for w in weapons:
        for a in armor:
            # Rings: 0, 1 o 2
            for rcount in [0, 1, 2]:
                for rs in itertools.combinations(rings, rcount):

                    # Costo y stats del jugador
                    cost = w[1] + a[1] + sum(r[1] for r in rs)
                    dmg = w[2] + a[2] + sum(r[2] for r in rs)
                    arm = w[3] + a[3] + sum(r[3] for r in rs)

                    # Simular pelea
                    player_wins = does_player_win(
                        player_hp=100,
                        player_dmg=dmg,
                        player_armor=arm,
                        boss_hp=boss_hp,
                        boss_dmg=boss_dmg,
                        boss_armor=boss_armor
                    )

                    # Part 1
                    if player_wins:
                        min_cost_win = min(min_cost_win, cost)

                    # Part 2
                    if not player_wins:
                        max_cost_lose = max(max_cost_lose, cost)

    return min_cost_win, max_cost_lose


# ----------------------------------------------------------
# Ejecutar (ejemplo)
# ----------------------------------------------------------
with open("input.txt") as f:
    inp = f.read()
p1, p2 = solve(inp)
print("Part 1:", p1)
print("Part 2:", p2)
