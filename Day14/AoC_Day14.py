import re

# Parseo input


def parse_reindeers(text):
    data = []
    for line in text.strip().splitlines():
        m = re.match(
            r"(\w+) can fly (\d+) km/s for (\d+) seconds, "
            r"but then must rest for (\d+) seconds\.",
            line,
        )
        if not m:
            continue
        name, speed, fly_time, rest_time = m.groups()
        data.append((name, int(speed), int(fly_time), int(rest_time)))
    return data


#Distancia recorrida después de T seg
def distance_after(reindeer, T):
    _, speed, fly_time, rest_time = reindeer
    cycle = fly_time + rest_time
    full_cycles = T // cycle
    remaining = T % cycle
    flying_extra = min(fly_time, remaining)
    return full_cycles * fly_time * speed + flying_extra * speed

#Part 1
def part1(reindeers, T=2503):
    return max(distance_after(r, T) for r in reindeers)

#Part 2
def part2(reindeers, T=2503):
    #Dist actual cada reno
    dist = {name: 0 for name, _, _, _ in reindeers}
    #Pts obtenidos
    points = {name: 0 for name, _, _, _ in reindeers}
    #Estados de vuelo
    timers = {}
    for name, speed, fly_time, rest_time in reindeers:
        timers[name] = {
            "speed": speed,
            "fly_time": fly_time,
            "rest_time": rest_time,
            "is_flying": True,
            "time_left": fly_time, 
        }
    for _ in range(T):
        #Actualizar estado cada reno
        for name in dist:
            st = timers[name]
            if st["is_flying"]:
                dist[name] += st["speed"]
            st["time_left"] -= 1
            if st["time_left"] == 0:
                st["is_flying"] = not st["is_flying"]
                st["time_left"] = st["fly_time"] if st["is_flying"] else st["rest_time"]
        #Dar puntos a lideres
        max_dist = max(dist.values())
        for name in dist:
            if dist[name] == max_dist:
                points[name] += 1
    return max(points.values())


with open("input.txt") as f:
    text = f.read()
    
reindeers = parse_reindeers(text)

print("Part 1: ", part1(reindeers))
print("Part 2: ", part2(reindeers))