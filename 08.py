import sys

with open(sys.argv[1] if len(sys.argv) > 1 else sys.argv[0][-5:-3] + ".in") as file:
    data = file.readlines()
    data = [line.strip() for line in data]

seed = data[0].split(" ")[1]
start = int(data[1].split(" ")[2])
length = int(data[2].split(" ")[2])

pw = seed + ""
n=1
while len(pw) < (start+length-1):
    i = n
    j = n+n
    sub = pw[i-1:j-1]
    pw += sub[::-1]
    n+=1

print("Part 1:", pw[start-1:start+length-1])
