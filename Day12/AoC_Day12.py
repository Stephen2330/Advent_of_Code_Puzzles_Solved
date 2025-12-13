import json

with open("input.txt", 'r') as f:
    data = json.loads(f.read())

#Parte 1
def sum_all_numbers(obj):
    """Suma todos los objetos sin importar donde estén"""
    if isinstance(obj, int):
        return obj
    if isinstance(obj, list):
        return sum(sum_all_numbers(x) for x in obj)
    if isinstance(obj, dict):
        return sum(sum_all_numbers(v) for v in obj.values())
    return 0

part1 = sum_all_numbers(data)
print("Parte 1: ", part1)

#parte 2
def sum_without_red(obj):
    """Suma numeros ignorando "red" """
    if isinstance(obj, int):
        return obj
    if isinstance(obj, list):
        return sum(sum_without_red(x) for x in obj)
    if isinstance(obj, dict):
        if "red" in obj.values():
            return 0
        return sum(sum_without_red(v) for v in obj.values())
    return 0

part2 = sum_without_red(data)
print("Parte 2: ", part2)
    