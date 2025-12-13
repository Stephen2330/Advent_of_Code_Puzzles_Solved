start_password = "vzbxkghb"

FORBIDDEN = set("iol")

def has_straight(pw):
    for i in range(len(pw) - 2):
        a, b, c = ord(pw[i]), ord(pw[i+1]), ord(pw[i+2])
        if b == a + 1 and c == b + 1:
            return True
    return False

def has_two_pairs(pw):
    pairs = set()
    i = 0
    while i < len(pw) - 1:
        if pw[i] == pw[i+1]:
            pairs.add(pw[i])
            i += 2
        else:
            i += 1
    return len(pairs) >= 2

def valid_password(pw):
    if any(ch in FORBIDDEN for ch in pw):
        return False
    if not has_straight(pw):
        return False
    if not has_two_pairs(pw):
        return False
    return True

def increment_password(pw):
    pw = list(pw)
    i = len(pw) - 1
    while i >= 0:
        if pw[i] == 'z':
            pw[i] = 'a'
            i -= 1
        else:
            pw[i] = chr(ord(pw[i]) + 1)
            break
    else:
        pw = ['a'] + pw
    for j, ch in enumerate(pw):
        if ch in FORBIDDEN:
            nxt = ord(ch) + 1
            while chr(nxt) in FORBIDDEN:
                nxt += 1
            pw[j] = chr(nxt)
            for t in range(j+1, len(pw)):
                pw[t] = 'a'
            break
    return "".join(pw)

def find_next_password(start):
    pw = increment_password(start)
    while not valid_password(pw):
        pw = increment_password(pw)
    return pw

part1 = find_next_password(start_password)
print("Parte 1:", part1)

part2 = find_next_password(part1)
print("Parte 2:", part2)
