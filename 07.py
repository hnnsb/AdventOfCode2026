import sys
from collections import defaultdict, deque

from sympy import Eq, linsolve, symbols

sys.setrecursionlimit(10000)
with open(sys.argv[1] if len(sys.argv) > 1 else sys.argv[0][-5:-3] + ".in") as file:
    data = file.readlines()
    data = [line.strip() for line in data]

points = {}
betweens = defaultdict(list)
references = defaultdict(list)

for line in data:
    if "at" in line:
        point, _, _, coords = line.split(" ")
        points[point] = tuple(map(int, coords.split(",")))

    elif "between" in line:
        # B is exactly in the middle between A and C.
        b, _, _, a, _, c = line.split(" ")
        betweens[b].append((a, b, c))

    elif "from" in line:
        target, _, delta, _, ref = line.split(" ")
        references[target].append((ref, tuple(map(int, delta.split(",")))))

start = "SHOVEL"
Q = deque([start])
needed = set()
while Q:
    current = Q.popleft()
    needed.add(current)

    if current in points:
        continue

    if current in references:
        for ref, _ in references[current]:
            Q.append(ref)

    if current in betweens:
        for a, _, c in betweens[current]:
            Q.append(a)
            Q.append(c)

lookup = dict(points.items())
while needed:
    for p in list(needed):
        if p in lookup:
            needed -= {p}
            continue

        if p in references:
            for q, (dx, dy) in references[p]:
                if q in lookup:
                    qx, qy = lookup[q]
                    px, py = qx + dx, qy + dy
                    lookup[p] = (px, py)
                    needed -= {p}
                    break

        if p in betweens:
            for a, b, c in betweens[p]:
                if a in lookup and c in lookup:  # Unknown point in middle
                    ax, ay = lookup[a]
                    cx, cy = lookup[c]
                    bx, by = (ax + cx) / 2, (ay + cy) / 2
                    lookup[p] = (bx, by)
                    needed -= {p}
                    break

print("Part 1: ", ",".join(map(str, map(int, lookup[start]))), sep="")

symbols_dict = {}
eqs = []


def xy(p):
    if p not in symbols_dict:
        symbols_dict[p] = symbols(f"{p}_x {p}_y")
    return symbols_dict[p]


for p, refs in references.items():
    x, y = xy(p)
    for q, (dx, dy) in refs:
        qx, qy = xy(q)
        eqs.extend([Eq(x, qx + dx), Eq(y, qy + dy)])

for p, triples in betweens.items():
    xy(p)
    x, y = xy(p)
    for a, _, c in triples:
        ax, ay = xy(a)
        cx, cy = xy(c)
        eqs.extend([Eq(x, (ax + cx) / 2), Eq(y, (ay + cy) / 2)])

for p, (px, py) in points.items():
    x, y = xy(p)
    eqs.extend([Eq(x, px), Eq(y, py)])

symbols_ = sorted([v for pair in symbols_dict.values() for v in pair], key=str)
sol = linsolve(eqs, symbols_)
values = next(iter(sol))
sol_dict = dict(zip(symbols_, values))

print("Part 2: ", sol_dict[xy("X")[0]], ",", sol_dict[xy("X")[1]], sep="")
