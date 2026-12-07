from collections import defaultdict

with open("./input.txt", "r") as f:
    data = [x.strip().split(" ") for x in f.readlines()]

def sanitize(x):

    if "at" in x:
        # a, b = map(int, x[3].split(","))
        return [x[3]]
    elif "from" in x:
        a, b = map(int, x[2].split(","))
        return [x[4], a, b]
    else:
        return [x[3], x[5]]


d = {x[0]: sanitize(x) for x in data}

print(d)

cords = defaultdict(list)

def backtrack(x):

    if x in cords:
        return cords[x]

    info = d[x]
    if len(info) == 1:
        a, b = map(int, info[0].split(","))
        cords[x] = [a, b]
    elif len(info) == 2:
        bw1 = backtrack(info[0])
        bw2 = backtrack(info[1])
        cords[x] = [(bw1[0] + bw2[0]) //2, (bw1[1] + bw2[1]) //2]  
    else:
        relative = backtrack(info[0])
        cords[x] = [info[1] + relative[0], info[2] + relative[1]]

    return cords[x]

res = backtrack("SHOVEL")
p2 = backtrack("X")

print(f"part 1: {res[0]},{res[1]}")
print(f"part 2: {p2[0]},{p2[1]}")