#!/usr/bin/env python3
"""
AoC 2025 - Day 12: Christmas Tree Farm
Backtracking optimizado con bitmasks (reemplaza DLX).
Lee input.txt en el mismo dir, imprime cuántas regiones pueden acomodar las piezas.

Guardar como: aoc2025_day12_backtrack.py
Ejecutar: python aoc2025_day12_backtrack.py
"""

from collections import defaultdict
import re
import sys
sys.setrecursionlimit(10000)

# -------------------------
# Parser (mismo formato)
# -------------------------
def parse_input(path="input.txt"):
    with open(path, "r", encoding="utf-8") as f:
        raw = [ln.rstrip("\n") for ln in f]

    if raw and raw[0].startswith('\ufeff'):
        raw[0] = raw[0].lstrip('\ufeff')

    i = 0
    n = len(raw)
    shapes = {}
    region_pattern = re.compile(r"^\s*(\d+)x(\d+)\s*:")
    shape_header = re.compile(r"^\s*(\d+)\s*:\s*$")

    while i < n:
        line = raw[i]
        if not line.strip():
            i += 1
            continue
        if region_pattern.match(line):
            break
        m = shape_header.match(line)
        if m:
            idx = int(m.group(1))
            i += 1
            rows = []
            while i < n:
                if raw[i].strip() == "":
                    break
                if shape_header.match(raw[i]) or region_pattern.match(raw[i]):
                    break
                if re.search(r"[#.]", raw[i]):
                    rows.append(raw[i].strip())
                    i += 1
                else:
                    break
            while rows and all(c == '.' for c in rows[-1]):
                rows.pop()
            shapes[idx] = rows
        else:
            i += 1

    regions = []
    while i < n:
        line = raw[i].strip()
        i += 1
        if not line:
            continue
        m = region_pattern.match(line)
        if not m:
            continue
        W = int(m.group(1))
        H = int(m.group(2))
        rest = line[m.end():].strip()
        counts = [int(x) for x in rest.split()] if rest else []
        regions.append((W, H, counts))
    # normalize shapes to coords
    shapes_coords = {}
    for idx, rows in shapes.items():
        coords = set()
        for y, r in enumerate(rows):
            for x, ch in enumerate(r):
                if ch == '#':
                    coords.add((x, y))
        shapes_coords[idx] = coords
    return shapes_coords, regions

# -------------------------
# transforms
# -------------------------
def normalize(coords):
    if not coords:
        return frozenset()
    minx = min(x for x, y in coords)
    miny = min(y for x, y in coords)
    return frozenset(((x - minx, y - miny) for x, y in coords))

def rotations_and_flips(coords):
    variants = set()
    pts = list(coords)
    for flip_x in (False, True):
        for rot in range(4):
            transformed = []
            for (x, y) in pts:
                x1, y1 = x, y
                if flip_x:
                    x1 = -x1
                rx, ry = x1, y1
                for _ in range(rot):
                    rx, ry = ry, -rx
                transformed.append((rx, ry))
            variants.add(normalize(transformed))
    if not variants:
        return [frozenset()]
    return list(variants)

# -------------------------
# placement generation (bitmasks)
# -------------------------
def generate_placements_for_shape(shape_coords, W, H):
    variants = rotations_and_flips(shape_coords)
    placements = set()
    for v in variants:
        if not v:
            continue
        max_x = max(x for x, y in v)
        max_y = max(y for x, y in v)
        max_ox = W - (max_x + 1)
        max_oy = H - (max_y + 1)
        if max_ox < 0 or max_oy < 0:
            continue
        for oy in range(0, max_oy + 1):
            for ox in range(0, max_ox + 1):
                bits = 0
                ok = True
                for x, y in v:
                    gx = ox + x
                    gy = oy + y
                    if not (0 <= gx < W and 0 <= gy < H):
                        ok = False
                        break
                    pos = gy * W + gx
                    bits |= (1 << pos)
                if ok:
                    placements.add(bits)
    return sorted(placements)  # return sorted list for stable ordering

# -------------------------
# main solver per region
# - shapes_with_counts: list of (shape_idx, count)
# - placements_per_shape: dict shape_idx -> [bitmask,...]
# -------------------------
def can_fill_region(W, H, needed_counts, shapes_coords):
    # normalize needed_counts to shapes available
    max_idx = max(shapes_coords.keys()) if shapes_coords else -1
    need = [0] * (max_idx + 1)
    for i, c in enumerate(needed_counts):
        if i <= max_idx:
            need[i] = c

    total_instances = sum(need)
    if total_instances == 0:
        return True

    total_cells = W * H
    # area quick check
    required_cells = 0
    for s, cnt in enumerate(need):
        if cnt > 0:
            required_cells += len(shapes_coords.get(s, set())) * cnt
    if required_cells > total_cells:
        return False

    # generate placements per shape (cached per region)
    placements = {}
    for s, cnt in enumerate(need):
        if cnt > 0:
            placements[s] = generate_placements_for_shape(shapes_coords[s], W, H)
            if not placements[s]:
                return False

    # Build shape groups: (shape_idx, count, placements_list, piece_size)
    groups = []
    for s, cnt in enumerate(need):
        if cnt > 0:
            groups.append((s, cnt, placements[s], len(shapes_coords[s])))

    # Sort groups: hardest first -> few placements per required instance; tie-break larger piece
    groups.sort(key=lambda t: (max(1, len(t[2]) // t[1]), -t[3]))

    # Precompute remaining_cells_needed suffix sums for pruning
    sizes = [g[3] * g[1] for g in groups]
    suffix_needed = [0] * (len(sizes) + 1)
    for i in range(len(sizes) - 1, -1, -1):
        suffix_needed[i] = suffix_needed[i + 1] + sizes[i]

    # memoization of failed states
    memo_fail = set()

    # helper: try to pick k non-overlapping placements from list P (sorted) with indices strictly increasing to avoid perms.
    def choose_k_placements(P, k, start_idx, occupied, needed_space_hint):
        """
        Generator that yields new_occupied masks after placing k placements from P[start_idx:]
        Uses recursion; prunes early if remaining available placement count insufficient.
        """
        n = len(P)
        # quick prune: if not enough placements left to pick
        if n - start_idx < k:
            return
        # recursive pick
        def rec(p_idx, picked, occ):
            if picked == k:
                yield occ
                return
            # remaining needed
            remaining_to_pick = k - picked
            # for loop over choices
            i = p_idx
            # upper bound: last start index for which there are enough placements left
            last_start = n - remaining_to_pick
            while i <= last_start:
                bits = P[i]
                if (bits & occ) == 0:
                    new_occ = occ | bits
                    # simple area prune: count remaining free bits in grid vs needed_space_hint if provided
                    yield from rec(i + 1, picked + 1, new_occ)
                i += 1
        yield from rec(start_idx, 0, occupied)

    # main dfs over groups
    def dfs(group_idx, occupied):
        key = (group_idx, occupied)
        if key in memo_fail:
            return False
        # pruning by area: if free cells < remaining needed -> fail
        free_cells = total_cells - occupied.bit_count()
        if free_cells < suffix_needed[group_idx]:
            memo_fail.add(key)
            return False
        if group_idx == len(groups):
            # placed all groups
            return True
        s_idx, count, P, piece_sz = groups[group_idx]
        nP = len(P)
        # further prune: if count * piece_sz > free_cells -> fail early
        if count * piece_sz > free_cells:
            memo_fail.add(key)
            return False
        # Now iterate possible ways to place 'count' placements from P
        # Use generator choose_k_placements
        # Additional optimization: if count == 1, simpler loop
        if count == 1:
            # try placements in order
            for i in range(nP):
                bits = P[i]
                if (bits & occupied) == 0:
                    new_occ = occupied | bits
                    if dfs(group_idx + 1, new_occ):
                        return True
            memo_fail.add(key)
            return False
        else:
            # count > 1: enumerate combinations with ordering
            # We will pick k placements with strictly increasing indices to avoid equivalent permutations
            # To reduce branching, we can try placements in order but earliest-first tends to be good.
            # We'll generate new occupied masks via choose_k_placements
            # Potential optimization: if len(P) is huge and count small, combination count may still be big.
            # But groups were ordered by scarcity so this should be limited.
            gen = choose_k_placements(P, count, 0, occupied, None)
            for new_occ in gen:
                if dfs(group_idx + 1, new_occ):
                    return True
            memo_fail.add(key)
            return False

    return dfs(0, 0)

# -------------------------
# Main
# -------------------------
def main():
    shapes_coords, regions = parse_input("input.txt")
    if not regions:
        print("No regions found in input.txt")
        return
    total = len(regions)
    ok_count = 0
    for idx, (W, H, counts) in enumerate(regions, start=1):
        print(f"Resolving region {idx}/{total}: {W}x{H} counts={counts}")
        try:
            ok = can_fill_region(W, H, counts, shapes_coords)
        except Exception as e:
            print(f"Error while solving region {idx}: {e}")
            ok = False
        print("  -> ", "OK" if ok else "NO")
        if ok:
            ok_count += 1
    print(f"\nResultado: {ok_count} regiones pueden acomodar las piezas de {total} regiones.")

if __name__ == "__main__":
    main()
