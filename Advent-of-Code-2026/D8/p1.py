from collections import defaultdict

with open("./input.txt", "r") as f:
    data = [x.strip().split(" ") for x in f.readlines()]

print(data)

seed = data[0][1]

start = int(data[1][2])
l = int(data[2][2])

i = 1
s = 0
while len(seed) < start + l:
    sub = seed[s:s+i]
    # print(seed, sub)
    sub = "".join(reversed(sub))
    seed = seed + sub
    s = i
    i += 1

print(seed[start-1: start+l-1])