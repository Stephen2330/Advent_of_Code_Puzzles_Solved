from pathlib import Path

input_data = Path("input.txt").read_text().splitlines()
initial_state = input_data[0].split(" ")[2]
rules = {line.split(" => ")[0]: line.split(" => ")[1]=='#' for line in input_data[2:]}

# Representamos solo posiciones con plantas
state = {i for i, c in enumerate(initial_state) if c=='#'}

def next_gen(state, rules):
    new_state = set()
    min_p, max_p = min(state), max(state)
    for i in range(min_p-2, max_p+3):
        window = tuple(j in state for j in range(i-2, i+3))
        # Convertimos ventana a string para lookup
        key = ''.join('#' if x else '.' for x in window)
        if rules.get(key, False):
            new_state.add(i)
    return new_state

# ----------------------
# Parte 1
# ----------------------
curr = state.copy()
for _ in range(20):
    curr = next_gen(curr, rules)

p1 = sum(curr)
print("Día 12 - Parte 1:", p1)

# ----------------------
# Parte 2
# ----------------------
curr = state.copy()
seen = {}
gen = 0
while True:
    key = tuple(sorted(i - min(curr) for i in curr))  # patrón relativo
    if key in seen:
        last_gen, last_min = seen[key]
        shift = min(curr) - last_min
        remaining = 50_000_000_000 - gen
        p2 = sum(i + remaining*shift for i in curr)
        break
    seen[key] = (gen, min(curr))
    curr = next_gen(curr, rules)
    gen += 1

print("Día 12 - Parte 2:", p2)
