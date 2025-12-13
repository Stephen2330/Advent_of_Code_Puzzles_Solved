import itertools
import math

def read_input(filename="input.txt"):
    with open(filename) as f:
        return [int(line.strip()) for line in f]

def quantum_entanglement(group):
    prod = 1
    for x in group:
        prod *= x
    return prod

def find_best_group(weights, n_groups):
    total = sum(weights)
    if total % n_groups != 0:
        raise ValueError("No se puede dividir en grupos iguales")
    target = total // n_groups

    # Orden descendente para podar combinaciones más rápido
    weights = sorted(weights, reverse=True)
    best_qe = None
    best_len = None

    # Empieza con el tamaño mínimo posible
    for size in range(1, len(weights)):
        valid_groups = []
        for combo in itertools.combinations(weights, size):
            if sum(combo) == target:
                valid_groups.append(combo)
        if valid_groups:
            # Encontramos combinaciones de menor tamaño
            best_qe = min(quantum_entanglement(g) for g in valid_groups)
            return best_qe
    return None

if __name__ == "__main__":
    packages = read_input("input.txt")

    # Part 1: 3 grupos
    part1 = find_best_group(packages, 3)
    print("Part 1 (3 groups):", part1)

    # Part 2: 4 grupos
    part2 = find_best_group(packages, 4)
    print("Part 2 (4 groups):", part2)
