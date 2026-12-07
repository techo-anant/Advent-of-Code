from collections import defaultdict
import sys

with open("./input.txt", "r") as f:
# with open("./check.txt", "r") as f:
    data = [x.strip().split(" ") for x in f.readlines()]

cords = {}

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
# seen = set()
# def backtrack(x, seen):
#     if x in seen:
#         return None
#     l = d[x]
#     # l = list(sorted(l, key=lambda k: len(k)))
#     s = seen.copy()
#     # print(x, l)
#     s.add(x)
#     for info in l:
#         # try:
#         if len(info) == 2:

#             bw1 = backtrack(info[0], s) if info[0] not in cords else cords[info[0]]
#             bw2 = backtrack(info[1], s) if info[1] not in cords else cords[info[1]]
#             if bw1 and bw2:
#                 cords[x] = [(bw1[0] + bw2[0]) //2, (bw1[1] + bw2[1]) //2]
#                 break

#         elif len(info) == 3:

#             relative = backtrack(info[0], s) if info[0] not in cords else cords[info[0]]
#             if relative:
#                 cords[x] = [info[1] + relative[0], info[2] + relative[1]]
#                 break

#         else:

#             bw1 = backtrack(info[1], s) if info[1] not in cords else cords[info[1]]
#             bw2 = backtrack(info[3], s) if info[3] not in cords else cords[info[3]]
#             if bw1 and bw2:
#                 cords[x] = [2*bw1[0] - bw2[0], 2*bw1[1] - bw2[1]]
#                 break

#         # except Exception as e: # handles list index out of bound excpetion
#         #     print(x, e)
#         #     continue

#     if x not in cords:
#         # print("unable to find", x, "checked", l)
#         return None
#     else:
#         return cords[x]

# target = "SHOVEL"
target = "X"

while True:
    c = cords.copy()
    for node in d.keys():
        if node in cords:
            continue

        l = d[node]
        for info in l:
            if len(info) == 2:
                a, b = info
                if a not in cords or b not in cords:
                    continue
                bw1, bw2 = cords[a], cords[b]
                if bw1 and bw2:
                    cords[node] = [(bw1[0] + bw2[0]) //2, (bw1[1] + bw2[1]) //2]
                break
            elif len(info) == 3:
                a = info[0]
                if a not in cords:
                    continue
                relative = cords[a]
                if relative:
                    cords[node] = [info[1] + relative[0], info[2] + relative[1]]
                    break
            else:
                a, b = info[1], info[3]
                if a not in cords or b not in cords:
                    continue
                bw1, bw2 = cords[a], cords[b]
                if bw1 and bw2:
                    cords[node] = [2*bw1[0] - bw2[0], 2*bw1[1] - bw2[1]]
                    break

    if cords == c:
        break


# # print(d["SHOVEL"])
# res = backtrack("SHOVEL", set())
# print(f"part 1: {res[0]},{res[1]}")


# p2 = backtrack("X", set())
# if p2:
#     print(f"part 2: {p2[0]},{p2[1]}")
print(cords)

print(cords[target])