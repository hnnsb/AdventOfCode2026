import sys
from collections import defaultdict
import math

from helper.grid import NDMatrix

with open(sys.argv[1] if len(sys.argv) > 1 else sys.argv[0][-5:-3] + ".in") as file:
    data = file.readlines()
    data = [line.strip() for line in data]

adj = defaultdict(set)
for line in data:
    light, neighbors = line.split("-")
    for neighbor in neighbors.split(","):
        adj[light].add(neighbor)
        adj[neighbor].add(light)

for k, v in adj.items():
    assert len(v) <= 4

corners = []
for k, v in adj.items():
    if len(v) == 2:
        corners.append(k)
assert len(corners) == 4
start = sorted(corners)[3]  # Always pick the same corner to start with, so that the output is deterministic

N = int(math.sqrt(len(adj)))
grid = NDMatrix([["_" for _ in range(N)] for _ in range(N)])
grid[(0, 0)] = start
# Alwyays pick the same neighbor to start with, so that the output is deterministic
neighbors = list(sorted(adj[start]))
grid[(0, 1)] = neighbors[0]
grid[(1, 0)] = neighbors[1]

visited = {start, neighbors[0], neighbors[1]}

# Fill two border sides first, since for each edge cell, there is only one
# candidate that can be placed there, if we visited one neighbor already.
for i in range(2, N):
    prev = grid[(0, i-1)]
    candidates = adj[prev] - visited
    candidates = list(filter(lambda x: len(adj[x]) < 4, candidates))
    assert len(candidates) == 1
    grid[(0, i)] = candidates[0]
    visited.add(candidates[0])

    prev = grid[(i-1, 0)]
    candidates = adj[prev] - visited
    candidates = list(filter(lambda x: len(adj[x]) < 4, candidates))
    assert len(candidates) == 1
    grid[(i, 0)] = candidates[0]
    visited.add(candidates[0])

# Now fill the rest of the grid. For each cell, we can find the candidate by
# looking at the two neighbors that are already placed.
for r in range(1, N):
    for c in range(1, N):  # N-r for part 1
        prev_row = grid[(r-1, c)]
        prev_col = grid[(r, c-1)]
        candidates = adj[prev_row].intersection(adj[prev_col]) - visited
        assert len(candidates) == 1, candidates
        candidate = candidates.pop()
        grid[(r, c)] = candidate
        visited.add(candidate)

print("Part 1:", grid[(N//2, N//2)])

# Part 2 solution is no general, but we can solve it for this specific input.
with open("06.out", "w") as file:
    for r in range(N):
        for c in range(N):
            id = grid[(r, c)]
            if id in ["1", "2", "3"]:
                file.write(id)  # type: ignore
            elif id == "2026":
                file.write("X")
            else:
                file.write("_")
            if c < N-1:
                file.write(", ")

        file.write("\n")

# Looking at the output and the target coordinates, we can see that the grid is
# needs to be mirrored on the x-axis.
grid2 = NDMatrix(list(reversed(grid.data)))
# This put the three points in correct relative positions.

# Now we need to translate the coordinates of the targets to the new grid. We
# can do this by finding the offset between the current coordinates and the
# target coordinates.
current_1 = grid2.find("1")
current_2 = grid2.find("2")
current_3 = grid2.find("3")
print(current_1, current_2, current_3)

target_1 = (47, 30)
target_2 = (29, 59)
target_3 = (56, 36)

dr, dc = target_1[0]-current_1[0], target_1[1]-current_1[1]

assert current_2[0] + dr, current_2[1] + dc == target_2
assert current_3[0] + dr, current_3[1] + dc == target_3
goal = grid2.find("2026")

print("Part 2:", (goal[0]+dr, goal[1]+dc))
