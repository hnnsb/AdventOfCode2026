import sys

with open(sys.argv[1] if len(sys.argv) > 1 else sys.argv[0][-5:-3] + ".in") as file:
    data = file.readlines()
    data = [line.strip() for line in data]

p1 = 0
p2 = 0

def is_square(start, step):
    """
        Check if the square defined by the starting point and step exists.
        
        Example:
        >>> data = [
        >>>     ".#...",
        >>>     "....#",
        >>>     "#....",
        >>>     "...#."
        >>> ]
        >>> start = (0, 1)
        >>> step = (1, 3)
        >>> is_square(start, step)
        True
        
    """
    r,c = start
    assert r>=0 and c>=0, "Starting point must have non-negative coordinates"
    dr,dc = step
    assert dr>=0 and dc>=0, "Step must have non-negative coordinates"

    if any([r+dr < 0, c+dc < 0, r+dr+dc < 0, c+dc-dr < 0, r+dc < 0, c-dr < 0]):
        return False
    return data[r][c] == data[r+dr][c+dc] == data[r+dr+dc][c+dc-dr] == data[r+dc][c-dr]

for r,row in enumerate(data):
    for c,char in enumerate(row):
        if char == "#":
            for cc in range(1, len(row)-c):
                if row[c+cc] == "#" and r+cc < len(data) and is_square((r,c), (0,cc)): 
                    p1 += 1
                    
print("Part 1:", p1)

for r,row in enumerate(data):
    for c,char in enumerate(row):
        if char == "#":
            for rr in range(len(data)-r):
                for cc in range(1, len(row)-c):
                    if data[r+rr][c+cc] == "#" and r+rr+cc < len(data) and is_square((r,c),(rr,cc)):
                        p2+=1

print("Part 2:", p2)
