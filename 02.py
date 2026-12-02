import sys
from collections import Counter

with open(sys.argv[1] if len(sys.argv) > 1 else sys.argv[0][-5:-3] + ".in") as file:
    data = file.readline()

p2 = 0
waypoints = "roygbv"


def part_1(instructions):
    pos = 0
    for op in instructions:
        pos += 1
        while op != waypoints[pos % len(waypoints)]:
            pos += 1
    return pos


def part_2(instructions):
    op_count = Counter(instructions)
    # Maximize distance when switching op, to take the waypoint furthest away.
    prio_list = "rvbgyo"
    prev_p = "r"
    
    distance = 0
    for p in prio_list:
        if p in op_count:
            # Distance to the next waypoint can be deduced from the prio_list order. Then count-1 times 6 for the remaining occurrences.
            distance += 6 - (prio_list.index(p) - prio_list.index(prev_p)) + 6 * (op_count[p]-1)
            prev_p = p

    return distance


print("Part 1:", part_1(data))
print("Part 2:", part_2(data))


# Different solution to part 2:
# Build alternative instructions and reuse part 1.
op_count = Counter(data)
prio_list = "rvbgyo"
alternative_instructions = ""
for key in prio_list:
    alternative_instructions += key*op_count[key]
assert part_1(alternative_instructions) == part_2(data)