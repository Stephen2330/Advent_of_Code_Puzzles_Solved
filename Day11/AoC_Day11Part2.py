from collections import defaultdict
import sys
sys.setrecursionlimit(10**7)

INPUT_FILE = "input.txt"

START = "svr"
END = "out"
A = "dac"
B = "fft"

def read_graph(path):
    g = defaultdict(list)
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or ":" not in line:
                continue
            node, rest = line.split(":", 1)
            node = node.strip()
            outs = rest.strip().split()
            g[node].extend(outs)
            for t in outs:
                g.setdefault(t, [])
    return g

graph = read_graph(INPUT_FILE)

# ----------------------------
# DP: count paths u -> v
# ----------------------------

from functools import lru_cache

@lru_cache(None)
def count_paths(u, target):
    if u == target:
        return 1
    total = 0
    for v in graph[u]:
        total += count_paths(v, target)
    return total

# ----------------------------
# DP paths requiring specific sequence
# svr -> A -> B -> out
# svr -> B -> A -> out
# ----------------------------

ans = (
    count_paths(START, A) * count_paths(A, B) * count_paths(B, END)
    +
    count_paths(START, B) * count_paths(B, A) * count_paths(A, END)
)

print(ans)
