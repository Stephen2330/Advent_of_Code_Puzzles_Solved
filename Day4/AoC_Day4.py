import hashlib

secret_key = "yzbqklnj"

def find_hash(prefix_zeros):
    """Encuentra el entero más pequeño n para que MD5(secret_key + str(n)) empiece con
    '0'*prefix_zeros"""
    n = 1
    target = '0' * prefix_zeros
    while True:
        text = secret_key + str(n)
        hash_hex = hashlib.md5(text.encode()).hexdigest()
        if hash_hex.startswith(target):
            return n
        n += 1

#parte 1:
part1 = find_hash(5)
print("Parte 1 - Menor n con hash empezando con 5 ceros: ", part1)

part2 = find_hash(6)
print("Parte 2 - Menor n con hash empezando con 6 ceros: ", part2)