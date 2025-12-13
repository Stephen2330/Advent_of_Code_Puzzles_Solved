import re

with open('input.txt', 'r') as f:
    strings = [line.strip() for line in f.readlines()]


#Parte 1
def is_nice_part1(s):
    #Al menos 3 vocales
    if len(re.findall(r'[aeiou]', s)) < 3:
        return False
    #Al menos 1 letra doble consecutiva
    if not re.search(r'(.)\1', s):
        return False
    #No contiene strings prohibidos
    if re.search(r'ab|cd|pq|xy', s):
        return False
    return True

nice_count_part1 = sum(1 for s in strings if is_nice_part1(s))
print("Parte 1 - Cantidad de nice strings: ", nice_count_part1)

#Parte 2
def is_nice_part2(s):
    #1 par de 2 letras que aparece al menos dos veces sin solaparse
    if not re.search(r'(..).*\1', s):
        return False
    #1 letra que se repite con exactamente una letra entre medio
    if not(re.search(r'(.).\1', s)):
        return False
    return True

nice_count_part2 = sum(1 for s in strings if is_nice_part2(s))
print("Parte 2 - Cantidad de nice strings: ", nice_count_part2)