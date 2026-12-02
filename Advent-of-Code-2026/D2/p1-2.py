with open("./input.txt", "r") as f:
    data = f.read().strip()

pos = {
    ".": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5,
    "r": 6,
}

def total_moved(data):
    res = 0
    prev = '.'

    for x in data:
        if pos[x] == pos[prev]:
            res += 6
        elif pos[x] > pos[prev]:
            res += pos[x] - pos[prev]
        else:
            res += 6 - pos[prev] + pos[x]
        prev = x

    return res

d = sorted([x for x in data], key=lambda x: pos[x], reverse=True) # not needed for part1

print(f"p1 : {total_moved(data)} \np2 : {total_moved(d)}")