def look_and_say(s):
    result = []
    i = 0
    while i < len(s):
        count = 1
        while i + 1 < len(s) and s[i] == s[i+1]:
            count += 1
            i += 1
        result.append(str(count))
        result.append(s[i])
        i += 1
    return "".join(result)

# Puzzle input
seq = "1321131112"

# Parte 1: 40 iteraciones
s = seq
for _ in range(40):
    s = look_and_say(s)
print("Parte 1:", len(s))

# Parte 2: 50 iteraciones
s = seq
for _ in range(50):
    s = look_and_say(s)
print("Parte 2:", len(s))
