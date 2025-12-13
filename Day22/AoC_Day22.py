import heapq
import itertools

# ================================
#   AoC 2015 - Day 22
#   Dijkstra / Estado mínimo mana
# ================================

# Estructura del estado del jugador
# state = {
#   "player_hp": int,
#   "player_mana": int,
#   "boss_hp": int,
#   "boss_damage": int,
#   "shield_timer": int,
#   "poison_timer": int,
#   "recharge_timer": int,
#   "spent": int
# }

# Costos de las spells
SPELLS = {
    "Magic Missile": {"cost": 53},
    "Drain":         {"cost": 73},
    "Shield":        {"cost": 113},
    "Poison":        {"cost": 173},
    "Recharge":      {"cost": 229},
}

def apply_effects(state):
    """Aplica efectos activos al inicio de turno (jugador o boss)."""

    if state["shield_timer"] > 0:
        state["shield_timer"] -= 1

    if state["poison_timer"] > 0:
        state["boss_hp"] -= 3
        state["poison_timer"] -= 1

    if state["recharge_timer"] > 0:
        state["player_mana"] += 101
        state["recharge_timer"] -= 1

def player_can_cast(state, spell):
    """Revisa si un spell se puede castear."""
    cost = SPELLS[spell]["cost"]
    if state["player_mana"] < cost:
        return False

    # Reglas especiales
    if spell == "Shield"   and state["shield_timer"] > 0:
        return False
    if spell == "Poison"   and state["poison_timer"] > 0:
        return False
    if spell == "Recharge" and state["recharge_timer"] > 0:
        return False

    return True

def cast_spell(state, spell):
    """Aplica el spell al estado."""
    cost = SPELLS[spell]["cost"]
    state["player_mana"] -= cost
    state["spent"] += cost

    if spell == "Magic Missile":
        state["boss_hp"] -= 4

    elif spell == "Drain":
        state["boss_hp"] -= 2
        state["player_hp"] += 2

    elif spell == "Shield":
        state["shield_timer"] = 6

    elif spell == "Poison":
        state["poison_timer"] = 6

    elif spell == "Recharge":
        state["recharge_timer"] = 5


def solve_with_dijkstra(initial, hard_mode=False):
    """
    Usa Dijkstra: estados = nodos, mana gastado = distancia.
    """
    # Priority queue: (spent, counter, state)
    pq = []
    counter = itertools.count()

    heapq.heappush(pq, (0, next(counter), initial))

    visited = {}  # (boss_hp, player_hp, mana, timers...) -> best_spent

    while pq:
        spent, _, state = heapq.heappop(pq)

        # Si el estado ya lo vimos con menor costo, ignorar
        key = (
            state["player_hp"], state["player_mana"],
            state["boss_hp"], state["shield_timer"],
            state["poison_timer"], state["recharge_timer"]
        )
        if key in visited and visited[key] <= spent:
            continue
        visited[key] = spent

        # Si el boss muere, este es el camino óptimo
        if state["boss_hp"] <= 0:
            return spent

        # ---- COMIENZA TURNO DEL JUGADOR ----
        new_state = state.copy()

        # Hard mode: jugador pierde 1 HP al inicio
        if hard_mode:
            new_state["player_hp"] -= 1
            if new_state["player_hp"] <= 0:
                continue

        # Efectos del turno del jugador
        apply_effects(new_state)
        if new_state["boss_hp"] <= 0:
            return new_state["spent"]

        # Intentar cada spell posible
        for spell in SPELLS:
            if not player_can_cast(new_state, spell):
                continue

            s2 = new_state.copy()
            cast_spell(s2, spell)

            if s2["boss_hp"] <= 0:  # boss muere antes de su turno
                return s2["spent"]

            # ---- TURNO DEL BOSS ----
            bstate = s2.copy()

            apply_effects(bstate)
            if bstate["boss_hp"] <= 0:
                return bstate["spent"]

            # Boss ataca
            armor = 7 if bstate["shield_timer"] > 0 else 0
            damage = max(1, bstate["boss_damage"] - armor)
            bstate["player_hp"] -= damage

            if bstate["player_hp"] <= 0:
                continue

            heapq.heappush(pq, (bstate["spent"], next(counter), bstate))

    return None  # debería no pasar

def solve_all(boss_hp, boss_damage):
    initial_state = {
        "player_hp": 50,
        "player_mana": 500,
        "boss_hp": boss_hp,
        "boss_damage": boss_damage,
        "shield_timer": 0,
        "poison_timer": 0,
        "recharge_timer": 0,
        "spent": 0
    }

    p1 = solve_with_dijkstra(initial_state, hard_mode=False)
    p2 = solve_with_dijkstra(initial_state, hard_mode=True)

    return p1, p2


# ======================
#    MAIN
# ======================
if __name__ == "__main__":
    # Tu input.txt ya lo leés aparte.
    # Aquí solo uso los valores típicos del puzzle:
    # (Poné los de tu archivo)
    boss_hp = 71
    boss_damage = 10

    part1, part2 = solve_all(boss_hp, boss_damage)
    print("Part 1:", part1)
    print("Part 2:", part2)
