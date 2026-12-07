from collections import defaultdict
import sys

with open("./input.txt", "r") as f:
# with open("./check.txt", "r") as f:
    data = [x.strip().split(" ") for x in f.readlines()]

cords = defaultdict(list)

def preprocess(data):
    d = defaultdict(set)
    for x in data:
        if "at" in x:
            cords[x[0]] = list(map(int, x[3].split(",")))
        elif "from" in x:
            a, b = map(int, x[2].split(","))
            m, n = -1*a, -1*b
            d[x[0]].add((x[4], a, b))
            d[x[4]].add((x[0], m, n))
        else:
            d[x[0]].add((x[3], x[5]))
            d[x[3]].add((2, x[0], -1, x[5]))
            d[x[5]].add((2, x[0], -1, x[3]))

    return d

d = preprocess(data)
# print(d)
seen = set()
def backtrack(x):
    l = d[x]
    # l = list(sorted(l, key=lambda k: len(k)))
    seen.add(x)
    # print(x, l)
    for info in l:
        try:
            if len(info) == 2:
                if info[0] not in seen and info[1] not in seen:
                    bw1 = backtrack(info[0]) if info[0] not in cords else cords[info[0]]
                    bw2 = backtrack(info[1]) if info[1] not in cords else cords[info[1]]
                    if bw1 and bw2:
                        cords[x] = [(bw1[0] + bw2[0]) //2, (bw1[1] + bw2[1]) //2]
                        break
            elif len(info) == 3:
                if info[0] not in seen:
                    relative = backtrack(info[0]) if info[0] not in cords else cords[info[0]]
                    if relative:
                        cords[x] = [info[1] + relative[0], info[2] + relative[1]]
                        break
            else:
                if info[1] not in seen and info[3] not in seen:
                    bw1 = backtrack(info[1]) if info[1] not in cords else cords[info[1]]
                    bw2 = backtrack(info[3]) if info[3] not in cords else cords[info[3]]
                    if bw1 and bw2:
                        cords[x] = [2*bw1[0] - bw2[0], 2*bw1[1] - bw2[1]]
                        break
    
        except Exception as e: # handles list index out of bound excpetion
            print(x, e)
            continue

    seen.discard(x)
    if x not in cords:
        # print("unable to find", x, "checked", l)
        return None
    else:
        return cords[x]

# print(d["SHOVEL"])
res = backtrack("SHOVEL")
print(f"part 1: {res[0]},{res[1]}")


p2 = backtrack("X")
if p2:
    print(f"part 2: {p2[0]},{p2[1]}")