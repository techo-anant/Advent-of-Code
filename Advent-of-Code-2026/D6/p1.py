from collections import defaultdict

with open("./input.txt", "r") as f:
    data = [x.strip().split("-") for x in f.readlines()]

adj = defaultdict(list)
for d in data:
    x, ys = d[0], d[1].split(",")
    for y in ys:
        adj[x].append(y)
        adj[y].append(x)

count = {k: len(adj[k]) for k in adj.keys()}
res = None

while count:
    m = min(count.values())
    to_remove = [x for x in count if count[x] == m]

    c = count.copy()
    for rem in to_remove:
        for y in adj[rem]:
            if y in c:
                c[y] -= 1
        c.pop(rem)
        res = rem
    count = c

print(res)


    
