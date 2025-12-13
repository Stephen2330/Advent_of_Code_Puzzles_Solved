#!/usr/bin/env python3
"""
AoC 2016 - Day 7: Internet Protocol Version 7
Lee 'input.txt' y calcula:
- Parte 1 (TLS): direcciones con ABBA fuera de [] y sin ABBA dentro de []
- Parte 2 (SSL): ABA en supernet con su correspondiente BAB en hypernet
"""

from pathlib import Path

INPUT_FILE = "input.txt"

def has_abba(seq):
    """Detecta si una secuencia contiene un ABBA válido."""
    for i in range(len(seq) - 3):
        a, b, c, d = seq[i:i+4]
        if a != b and a == d and b == c:
            return True
    return False

def get_aba_patterns(seq):
    """Retorna todas las subcadenas ABA de una secuencia."""
    abas = []
    for i in range(len(seq) - 2):
        a, b, c = seq[i:i+3]
        if a == c and a != b:
            abas.append(seq[i:i+3])
    return abas

def main():
    path = Path(INPUT_FILE)
    if not path.exists():
        print(f"No se encontró {INPUT_FILE}")
        return

    lines = [line.strip() for line in path.read_text().splitlines() if line.strip()]

    tls_count = 0
    ssl_count = 0

    for line in lines:
        # separar supernet y hypernet
        supernets = []
        hypernets = []

        temp = ""
        inside_brackets = False

        for ch in line:
            if ch == "[":
                if not inside_brackets:
                    supernets.append(temp)
                    temp = ""
                inside_brackets = True
            elif ch == "]":
                if inside_brackets:
                    hypernets.append(temp)
                    temp = ""
                inside_brackets = False
            else:
                temp += ch

        if inside_brackets:
            hypernets.append(temp)
        else:
            supernets.append(temp)

        # ---------------------
        # Parte 1: TLS
        # ---------------------
        super_has_abba = any(has_abba(s) for s in supernets)
        hyper_has_abba = any(has_abba(h) for h in hypernets)

        if super_has_abba and not hyper_has_abba:
            tls_count += 1

        # ---------------------
        # Parte 2: SSL
        # ---------------------
        abas = []
        for s in supernets:
            abas.extend(get_aba_patterns(s))

        # Convertir cada ABA en su BAB
        babs = {aba[1] + aba[0] + aba[1] for aba in abas}

        # ¿Algún BAB en hypernets?
        if any(any(bab in h for bab in babs) for h in hypernets):
            ssl_count += 1

    print("AoC 2016 — Day 7: Internet Protocol Version 7")
    print("---------------------------------------------")
    print("Parte 1 (TLS):", tls_count)
    print("Parte 2 (SSL):", ssl_count)

if __name__ == "__main__":
    main()
