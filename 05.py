from itertools import product
import sys
sys.setrecursionlimit(10000)

with open(sys.argv[1] if len(sys.argv) > 1 else sys.argv[0][-5:-3] + ".in") as file:
    data = file.read().strip()
    buttons = data.split(" ")


def apply(button, value):
    if button == "[oct]":
        new_value = int(oct(value)[2:])
    elif button == "[bksp]":
        new_value = value // 10
    elif button[1] == "*":
        new_value = value * int(button[2])
    elif button[1] == "/":
        new_value = value // int(button[2])
    elif len(button) == 3:  # e.g. "[3]"
        new_value = value * 10 + int(button[1])
    elif len(button) == 6:  # e.g. "[1->9]"
        new_value = int(str(value).replace(button[1], button[4]))
    else:
        assert False

    if new_value >= 10000:
        return value
    else:
        return new_value


possible = set()
for r in range(0, 4):
    for button_combination in product(buttons, repeat=r):
        value = 0
        for button in button_combination:
            value = apply(button, value)
        possible.add(value)

p1 = sum(possible)
print("Part 1:", p1)

possible = set()


def step(button, value):
    possible.add(value)
    new_value = apply(button, value)
    if new_value == value or new_value in possible:
        return

    for button in buttons:
        step(button, new_value)


for button in buttons:
    step(button, 0)

p2 = sum(possible)
print("Part 2:", p2)
