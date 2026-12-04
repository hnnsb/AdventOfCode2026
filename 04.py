import sys

with open(sys.argv[1] if len(sys.argv) > 1 else sys.argv[0][-5:-3] + ".in") as file:
    data = file.readlines()
    data = [line.strip() for line in data]

def find_pattern(barcode):
    for pattern_length in range(1, len(barcode)+1):
        table = [barcode[section_start:section_start+pattern_length] for section_start in range(0,len(barcode), pattern_length)]
        pattern = ["?" for _ in range(pattern_length)]

        possible = True
        for c in range(len(pattern)):
            candidates = {row[c] for row in table if c < len(row)}
            candidates.discard("?")

            if len(candidates) > 1:
                possible = False
                break

            if len(candidates) == 1:
                pattern[c] = candidates.pop()

        if possible:
            return pattern
    
    assert False, "No valid pattern found"

p1 = sum(len(find_pattern(barcode)) for barcode in data)
print("Part 1:", p1)

barcode = "".join(data)
pattern = find_pattern(barcode)
print("Part 2:", len(pattern))
