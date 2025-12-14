INPUT_FILE = "input.txt"


def fuel_part1(mass: int) -> int:
    return mass // 3 - 2


def fuel_part2(mass: int) -> int:
    total = 0
    while True:
        mass = mass // 3 - 2
        if mass <= 0:
            break
        total += mass
    return total

def main():
    with open(INPUT_FILE) as f:
        masses = [int(line.strip()) for line in f if line.strip()]
        
        
    part1 = sum(fuel_part1(m) for m in masses)
    part2 = sum(fuel_part2(m) for m in masses)
    
    print("Parte 1: ", part1)
    print("Parte 2: ", part2)
    
    
if __name__ == "__main__":
    main()