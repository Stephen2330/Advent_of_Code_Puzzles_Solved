# AoC 2020 - Day 12: Rain Risk

with open("input.txt", "r") as f:
    instructions = [(line[0], int(line[1:])) for line in f.readlines()]


def move_ship(instr, part2=False):
    x, y = 0, 0
    if part2:
        wx, wy = 10, 1
    else:
        dir_x, dir_y = 1, 0  # facing east
    
    for action, value in instr:
        if action in "NSEW":
            dx, dy = 0,0
            if action=='N': dy=value
            elif action=='S': dy=-value
            elif action=='E': dx=value
            elif action=='W': dx=-value
            if part2:
                wx += dx
                wy += dy
            else:
                x += dx
                y += dy
        elif action=='F':
            if part2:
                x += wx*value
                y += wy*value
            else:
                x += dir_x*value
                y += dir_y*value
        elif action in 'LR':
            # girar la nave (solo parte1) o waypoint (parte2)
            times = value // 90
            if action == 'L': times = (4 - times) % 4  # convertir L a equivalente R
            if part2:
                for _ in range(times):
                    wx, wy = wy, -wx
            else:
                for _ in range(times):
                    dir_x, dir_y = dir_y, -dir_x
    return abs(x)+abs(y)



print("Day 12 - Parte 1:", move_ship(instructions))
print("Day 12 - Parte 2:", move_ship(instructions, part2=True))
