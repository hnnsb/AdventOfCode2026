import sys
from collections import Counter

with open(sys.argv[1] if len(sys.argv) > 1 else sys.argv[0][-5:-3] + ".in") as file:
    data = file.readlines()
    data = [line.strip() for line in data]
    data = [int(number) for number in data]

counts = Counter(data)
top3 = counts.most_common(3)
top3Ids = [id for id, _ in top3]
p1 = top3Ids[0] * top3Ids[1] * top3Ids[2]

bot3 = counts.most_common()[-3:]
bot3Ids = [id for id, _ in bot3]
p2 = bot3Ids[0] * bot3Ids[1] * bot3Ids[2]

print("Part 1:", p1)
print("Part 2:", p2)
