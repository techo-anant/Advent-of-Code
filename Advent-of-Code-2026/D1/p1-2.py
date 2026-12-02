from collections import defaultdict

with open("./input.txt", "r") as f:
    data = [x.strip() for x in f.readlines()]

d = defaultdict(int)

for x in data:
    d[x] += 1

l = sorted(d.keys(), key=lambda k: d[k])
l = list(map(int, l))

print(f"Q 1: {l[-1] * l[-2] * l[-3]}") # part 1
print(f"Q 2: {l[0] * l[1] * l[2]}") # part 2