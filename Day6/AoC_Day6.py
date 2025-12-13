def parse_instructions(line):
    parts = line.split()
    if parts[0] == "toggle":
        mode = "toggle"
        start = parts[1]
        end = parts[3]
    else:
        mode = parts[1] #"on"/"off"
        start = parts[2]
        end = parts[4]
    x1, y1 = map(int, start.split(","))
    x2, y2 = map(int, end.split(","))
    return mode, x1, y1, x2, y2

def part1(instructions):
    #1000x1000 grid False
    grid = [[False] * 1000 for _ in range(1000)]
    for mode, x1, y1, x2, y2 in instructions:
        for x in range(x1, x2+1):
            row = grid[x]
            for y in range(y1, y2+1):
                if mode == "on":
                    row[y] = True
                elif mode == "off":
                    row[y] = False
                else: #toggle
                    row[y] = not row[y]
    return sum(row.count(True) for row in grid)

def part2(instructions):
    grid = [[0] * 1000 for _ in range(1000)]
    for mode, x1, y1, x2, y2 in instructions:
        for x in range(x1, x2+1):
            row = grid[x]
            for y in range(y1, y2+1):
                if mode == "on":
                    row[y] += 1
                elif mode == "off":
                    row[y] = max(0, row[y] - 1)
                else:  # toggle
                    row[y] += 2

    
    return sum(sum(row) for row in grid)

     

   


with open("input.txt", 'r') as f:
    instructions = [parse_instructions(line.strip()) for line in f]

print("Parte 1: ", part1(instructions))
print("parte 2: ", part2(instructions))