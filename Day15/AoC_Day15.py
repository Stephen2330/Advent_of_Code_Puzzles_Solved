import re
from itertools import product

def parse_line(line):
    pattern = (r"(\w+): capacity (-?\d+), durability (-?\d+), "
               r"flavor (-?\d+), texture (-?\d+), calories (-?\d+)")
    name, cap, dur, fla, tex, cal = re.match(pattern, line).groups()
    return name, (int(cap), int(dur), int(fla), int(tex), int(cal))


#Ingredientes
ingredients = []
with open("input.txt") as f:
    for line in f:
        name, vals = parse_line(line.strip())
        ingredients.append(vals)
        
#Cada elemento es lo que indica el patrón (pattern más arriba)
n = len(ingredients)

def score(amounts):
    """Calcula puntaje total con una lista de cantidades"""
    totals = [0, 0, 0, 0] #cap, dur, fla, tex
    
    for amt, (cap, dur, fla, tex, _) in zip(amounts, ingredients):
        totals[0] += amt * cap
        totals[1] += amt * dur
        totals[2] += amt * fla
        totals[3] += amt * tex
        
    if any(t <= 0 for t in totals):
        return 0
    
    s = 1
    for t in totals:
        s *= t
    return s

def calories(amounts):
    """Retorna cals totales"""
    return sum(amt * ingr[4] for amt, ingr in zip(amounts, ingredients)) 


best_part1 = 0
best_part2 = 0


#Fuerza bruta: todas las combinaciones que sumen 100
#product con rango hasta 100       
for amounts in product(range(101), repeat=n):
    if sum(amounts) != 100:
        continue
    
    sc = score(amounts)
    best_part1 = max(best_part1, sc)
    
    if calories(amounts) == 500:
        best_part2 = max(best_part2, sc)
        
        
print("Parte 1: ", best_part1)
print("Parte 2: ", best_part2)        